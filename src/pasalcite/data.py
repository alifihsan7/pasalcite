"""M1: build the pasal corpus.

The HF dataset is only used to discover regulations (catalog). Its Article column does not line up
with the text, so every pasal comes from official BPK PDFs (data/raw/official, OCR text layer).
"""

import csv
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

import duckdb
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
OFFICIAL = RAW / "official"
TEXT_CACHE = RAW / "text"
VERIFY_CSV = ROOT / "data" / "verification" / "pasal.csv"
HF_PARQUET = "hf://datasets/Azzindani/ID_REG_Parsed/*.parquet"

CSV_COLUMNS = ["pasal_id", "regulation", "regulation_title", "bab", "pasal", "text", "source", "verified", "notes"]


# ---------------------------------------------------------------- catalog


def build_catalog(out: Path = RAW / "catalog.parquet") -> Path:
    """One row per regulation. Reads only the metadata columns, never Content."""
    out.parent.mkdir(parents=True, exist_ok=True)
    duckdb.sql(
        f"""
        COPY (
            SELECT "Regulation Name" AS name, "Regulation Number" AS number, "Year" AS year,
                   "About" AS about, count(*) AS n_rows, count(DISTINCT "Article") AS n_articles
            FROM '{HF_PARQUET}'
            GROUP BY ALL
        ) TO '{out.as_posix()}' (FORMAT parquet)
        """
    )
    return out


# ---------------------------------------------------------------- text cleaning

_OCR_DIGITS = str.maketrans("OolIL", "00111")
_PAGE_BREAK = re.compile(
    # "SK No 115549 A" -> catchword -> [PRESIDEN / REPUBLIK INDONESIA] -> "-48-"; the catchword repeats the next page
    r"\n[^\n]*SK\s*No[^\n]*\n(?:[^\n]*\n){0,6}?[-_\s]*\d{1,4}[-_\s]*(?=\n)"
)
_HEADER_LINE = re.compile(
    r"^\s*(?:REPU\S*\s+INDONES\S*|[-_]\s*\d{1,4}\s*[-_]|SK\s*No\s*\S+(\s*[A-Z])?|(?:\S{0,3}\s)?jdih\.kemenkeu\.go\.id"
    r"|www\.djpp\.kemenkumham\.go\.id|\d{4},\s*No\.\s?\d+(?:\s+\d+)?)\s*$"  # Berita Negara footer: "2013, No.1521 2"
)
_CATCHWORD = re.compile(r"(\.\s?){3}\s*$|…\s*$")


def _is_presiden(line: str) -> bool:
    """OCR mangles the page header: PRESIDEN, FRES IDEN, FFIESIDEN, PRESTDEN..."""
    s = re.sub(r"\s", "", line).upper()
    return 6 <= len(s) <= 10 and SequenceMatcher(None, s, "PRESIDEN").ratio() >= 0.7


def is_header(line: str) -> bool:
    return bool(_HEADER_LINE.match(line)) or _is_presiden(line)


def pdf_text(stem: str) -> str:
    """Raw text of data/raw/official/<stem>.pdf, cached because the big PDFs take minutes."""
    cache = TEXT_CACHE / f"{stem}.txt"
    if not cache.exists():
        cache.parent.mkdir(parents=True, exist_ok=True)
        reader = PdfReader(OFFICIAL / f"{stem}.pdf")
        cache.write_text("\n".join(_page_text(p) for p in reader.pages), encoding="utf-8")
    return cache.read_text(encoding="utf-8")


def _page_text(page) -> str:
    """Plain extraction keeps words intact, but on some OCR pages it emits text out of reading order.
    Those pages are recognisable: the PRESIDEN header is not among the first lines. Only for them we
    pay the price of layout mode (double spaces, the odd glued word)."""
    text = page.extract_text() or ""
    lines = [ln for ln in text.split("\n") if ln.strip()]
    first_header = next((i for i, ln in enumerate(lines) if _is_presiden(ln)), None)
    if first_header is None or first_header <= 2:
        return text
    layout = page.extract_text(extraction_mode="layout")
    return "\n".join(re.sub(r"\s{2,}", " ", ln).strip() for ln in layout.split("\n") if ln.strip())


def fix_ocr(text: str) -> str:
    """Only fixes that are unambiguous; everything else is left for manual verification."""
    # needs a real digit, otherwise roman "Pasal II" would become "Pasal 11"
    text = re.sub(r"(?<=Pasal )([OolIL]*\d[\dOolI]*)(?=[A-Z]?\b)", lambda m: m.group(1).translate(_OCR_DIGITS), text)
    text = re.sub(r"(?m)^([({])\s*[lI][)1lI](?=\s)", "(1)", text)  # (l) -> (1)
    text = re.sub(r"(?m)^\(U(?=\s)", "(1)", text)  # "(U Piutang" -> "(1) Piutang"
    text = re.sub(r"(?m)^[({]\s*(\d)[1lI)}](?=\s)", r"(\1)", text)  # (21 / {21 -> (2); "(21)" is left alone
    text = re.sub(r"(?m)^[({]\s*(\d{1,2}[a-z])[1lI)}]", r"(\1)", text)  # (2a1 -> (2a)
    text = re.sub(r"ayat \((\d)[1lI](?=\s|dan|,)", r"ayat (\1)", text)
    text = re.sub(r"\bdan[lf] ?atau\b", "dan/atau", text)  # danlatau, danf atau
    text = re.sub(r"\bPasal(?=\d)", "Pasal ", text)  # Pasal24
    # O inside a number: 2O, 3O%, Rp2.5OO.OO0.0OO,O0; the token must hold a real digit and no letters
    text = re.sub(r"(?:(?<=Rp)|(?<![\w.,]))(?=[\dO.,]*\d)[\dO][\dO.,]*[\dO](?![\w])", lambda m: m.group(0).replace("O", "0"), text)
    text = re.sub(r"\b([\dlO]+(?:,\d+)?)o/o", lambda m: m.group(1).translate(_OCR_DIGITS) + "%", text)  # 5o/o, lOo/o
    return text


def clean(text: str) -> str:
    text = _PAGE_BREAK.sub("", text)
    text = re.sub(r"\n[^\n]{0,4}\n(?=\s*jdih\.kemenkeu\.go\.id)", "\n", text)  # paraf initials ("It", "/j") above the PMK watermark
    # PMK 168 sometimes puts ayat numbers in a separate column: they come out as lone "(1)" lines, detached from their text
    text = re.sub(r"(?m)^\(\s?\d+[a-z]?\)\s*$\n?", "", text)
    lines = [ln for ln in text.split("\n") if not is_header(ln) and not _CATCHWORD.search(ln)]
    return fix_ocr("\n".join(lines))


def unwrap(lines: list[str]) -> str:
    """Join PDF-wrapped lines; keep a newline before ayat "(1)", list items "a." and "1."."""
    out: list[str] = []
    for ln in (x.strip() for x in lines):
        if not ln:
            continue
        if not out or re.match(r"^(\(\d+[a-z]?\)|[a-z]\.\s|\d+\.\s)", ln):
            out.append(ln)
        elif out[-1].endswith("-"):
            out[-1] += ln
        else:
            out[-1] += " " + ln
    return "\n".join(out)


# ---------------------------------------------------------------- splitting into pasal

# OCR: "Pasal 1 1", "Pasal72", "Pasal l". Only used on base documents, which have no roman "Pasal II".
_HEADING = re.compile(r"^\s*Pa\s?sa[l1I]\s*([\dlIL](?:\s?[\dOolI]){0,2}[A-Z]?)\s*$")
_BAB = re.compile(r"^\s*BAB\s*([IVXLCivxlc1]+)\s*\.?\s*$")  # OCR: "BABI", "BAB xII"
_SUBSECTION = re.compile(r"^\s*(Bag\w{2,3}|Paragraf)\s+(Ke\S+|\d+)\s*$")  # "Bagran Ketiga" is OCR for Bagian
_CLOSING = re.compile(r"\n\s*(Ditetapkan di|Agar setiap orang mengetahuinya)")


def pasal_key(num: str) -> tuple[int, str]:
    m = re.match(r"(\d+)([A-Z]?)", num)
    return int(m.group(1)), m.group(2)


def body(text: str) -> str:
    """Batang tubuh only: drop PENJELASAN and LAMPIRAN."""
    m = re.search(r"\n\s*(PENJELASAN|LAMPIRAN)\s*(\n|I\b|ATAS)", text)
    return text[: m.start()] if m else text


def _is_heading(key: tuple[int, str], last: tuple[int, str], prev_line: str) -> bool:
    """A wrapped cross-reference ("... dimaksud dalam\\nPasal 6\\nayat (1)") looks like a heading.
    Accept the expected next number outright; accept a jump only after a finished sentence."""
    expected = key == (last[0] + 1, "") or (key[0] == last[0] and key[1] > last[1])
    return expected or (key > last and prev_line.rstrip().endswith((".", ";", ":")))


def split_pasal(text: str) -> list[dict]:
    """Split a cleaned body into pasal, with the BAB each pasal falls under."""
    units: list[dict] = []
    bab, last, skipping, prev = "", (0, ""), False, ""
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        cur_prev = prev
        if line.strip() and not skipping:
            prev = line
        if m := _BAB.match(line):
            title, j = [], i + 1
            while j < len(lines) and lines[j].strip().isupper() and not _HEADING.match(lines[j]):
                if not _BAB.match(lines[j]):  # page-break catchword repeats "BAB X"
                    title.append(lines[j].strip())
                j += 1
            roman = m.group(1).upper().replace("L", "I").replace("1", "I")
            bab = f"BAB {roman} {' '.join(title)}".strip()
            i, skipping, prev = j, False, "."  # a BAB title ends a block like a finished sentence
            continue
        num = (m := _HEADING.match(line)) and re.sub(
            r"^[\dOolIL]+", lambda d: d.group(0).translate(_OCR_DIGITS), m.group(1).replace(" ", "")
        )
        num = num and re.sub(r"(?<=\d)T$", "7", num)  # OCR "Pasal2T" is Pasal 27; inserted pasal use A, B, C
        if num and _is_heading(pasal_key(num), last, cur_prev):
            last = pasal_key(num)
            units.append({"pasal": num, "bab": bab, "lines": []})
            skipping = False
        elif _SUBSECTION.match(line):
            skipping, prev = True, "."  # "Bagian Kedua <title>" sits between pasal; skip until the next heading
        elif units and not skipping:
            units[-1]["lines"].append(line)
        i += 1
    for u in units:
        u["text"] = _unwrap_until_closing("\n".join(u.pop("lines")))
    return units


def _unwrap_until_closing(text: str) -> str:
    return unwrap(_CLOSING.split("\n" + text)[0].split("\n"))


# ---------------------------------------------------------------- amendments

_ITEM_END = re.compile(
    # the next amendment item; OCR often drops its number ("12."), so the number is optional and the
    # instruction itself has to be recognisable ("Ketentuan ... diubah", "Di antara ... disisipkan")
    r"\n\s*(?:[\dlI]{1,3}\s*\.\s*)?"
    # an instruction never contains a full stop before its verb; content sentences do
    r"(?:Ketentuan(?:[^.\n]|\n){0,250}?(?:diubah|dihapus)|Di\s+antara(?:[^.\n]|\n){0,200}?disisipkan"
    r"|Setelah\s+(?:Bag|Bab|BAB|Pasal)|Judul\s|Pasal\s+\d+[A-Z]?\s+dihapus|Penjelasan\s)"
    r"|\n\s*Pasal\s+[IVX]+\s*\n|\n\s*Agar setiap orang"
)


def omnibus_segment(text: str, law: str) -> str:
    """The part of an omnibus law that amends `law`, e.g. "6 Tahun 1983" (KUP), "[7T] Tahun 1983" (PPh)."""
    pattern = r"Beberapa\s+ketentuan\s+dalam\s+Undang-\s*Undang\s+Nomor\s+"
    start = re.search(pattern + law.replace(" ", r"\s+"), text)
    if not start:
        raise ValueError(f"no amendment segment for {law!r}")
    end = re.compile(r"Beberapa\s+ketentuan\s+dalam").search(text, start.end())
    return text[start.start() : end.start() if end else None]


def extract_amended(text: str, pasal: str) -> str:
    """Full new text of `pasal` from an amending law ("... sehingga Pasal X berbunyi sebagai berikut: Pasal X ...")."""
    m = re.search(rf"berbunyi\s+sebagai\s+berikut\s*:?\s*\n\s*Pasal\s+{pasal}\s*\n", text)
    if not m:
        raise ValueError(f"Pasal {pasal} not found as an amended pasal")
    end = _ITEM_END.search(text, m.end())
    return unwrap(text[m.end() : end.start() if end else None].split("\n"))


def roman_pasal(text: str, numeral: str) -> str:
    """Text of a closing article like "Pasal II" in an amending regulation."""
    m = re.search(rf"\n\s*Pasal\s+{numeral}\s*\n", text)
    if not m:
        raise ValueError(f"Pasal {numeral} not found")
    end = re.compile(r"\n\s*Pasal\s+[IVX]+\s*\n").search(text, m.end())
    return _unwrap_until_closing(text[m.end() : end.start() if end else None])


# ---------------------------------------------------------------- corpus

UU_PPH = "UU PPh"
UU_KUP = "UU KUP"
UU_PPN = "UU PPN"
PMK_68 = "PMK 68/2010"
TITLES = {
    "PP 55/2022": "Peraturan Pemerintah Nomor 55 Tahun 2022 tentang Penyesuaian Pengaturan di Bidang Pajak Penghasilan"
    " sebagaimana diubah dengan PP Nomor 20 Tahun 2026",
    "PP 20/2026": "Peraturan Pemerintah Nomor 20 Tahun 2026 tentang Perubahan atas PP Nomor 55 Tahun 2022",
    "PMK 168/2023": "Peraturan Menteri Keuangan Nomor 168 Tahun 2023 tentang Petunjuk Pelaksanaan Pemotongan Pajak"
    " atas Penghasilan sehubungan dengan Pekerjaan, Jasa, atau Kegiatan Wajib Pajak Orang Pribadi",
    UU_PPH: "Undang-Undang Nomor 7 Tahun 1983 tentang Pajak Penghasilan sebagaimana telah beberapa kali diubah",
    UU_KUP: "Undang-Undang Nomor 6 Tahun 1983 tentang Ketentuan Umum dan Tata Cara Perpajakan"
    " sebagaimana telah beberapa kali diubah",
    "PP 34/2017": "Peraturan Pemerintah Nomor 34 Tahun 2017 tentang Pajak Penghasilan atas Penghasilan dari Persewaan"
    " Tanah dan/atau Bangunan",
    "PP 58/2023": "Peraturan Pemerintah Nomor 58 Tahun 2023 tentang Tarif Pemotongan Pajak Penghasilan Pasal 21 atas"
    " Penghasilan sehubungan dengan Pekerjaan, Jasa, atau Kegiatan Wajib Pajak Orang Pribadi",
    PMK_68: "Peraturan Menteri Keuangan Nomor 68/PMK.03/2010 tentang Batasan Pengusaha Kecil Pajak Pertambahan Nilai"
    " sebagaimana diubah dengan PMK Nomor 197/PMK.03/2013",
    UU_PPN: "Undang-Undang Nomor 8 Tahun 1983 tentang Pajak Pertambahan Nilai Barang dan Jasa dan Pajak Penjualan"
    " atas Barang Mewah sebagaimana telah beberapa kali diubah",
}
# (regulation, pasal, source pdf, omnibus segment or None). Latest amending source per pasal, mapped 2026-12-02;
# UU PPh 2, 6, 8, 9 added for corpus v2 on 2026-12-03, after the v1 test run.
CONSOLIDATED = [
    (UU_PPH, "2", "PERPPU-2-2022", "[7T] Tahun 1983"),  # Cipta Kerja: subjek pajak, WNA residency
    (UU_PPH, "4", "UU-7-2021", "[7T] Tahun 1983"),
    (UU_PPH, "6", "UU-7-2021", "[7T] Tahun 1983"),
    (UU_PPH, "7", "UU-7-2021", "[7T] Tahun 1983"),
    (UU_PPH, "8", "UU-36-2008", None),
    (UU_PPH, "9", "UU-7-2021", "[7T] Tahun 1983"),
    (UU_PPH, "14", "UU-36-2008", None),
    (UU_PPH, "17", "UU-7-2021", "[7T] Tahun 1983"),
    (UU_PPH, "21", "UU-36-2008", None),
    (UU_PPH, "23", "UU-36-2008", None),  # v2
    (UU_PPH, "25", "UU-36-2008", None),
    (UU_KUP, "2", "UU-7-2021", "6 Tahun 1983"),  # HPP: ayat (1a) NIK as NPWP, (5) deleted, (10) added
    (UU_KUP, "3", "UU-28-2007", None),
    (UU_KUP, "7", "UU-28-2007", None),
    (UU_KUP, "9", "PERPPU-2-2022", "6 Tahun 1983"),
    (UU_KUP, "28", "UU-28-2007", None),
    (UU_PPN, "3A", "UU-42-2009", None),  # v2: kewajiban PKP, pengusaha kecil
    (UU_PPN, "4", "UU-42-2009", None),  # v2: objek PPN
    (UU_PPN, "4A", "UU-7-2021", "8 Tahun 1983"),  # v2; ayat (1) "Dihapus." sits in a column, see notes
    (UU_PPN, "7", "UU-7-2021", "8 Tahun 1983"),  # v2: tarif 11%/12%
    (UU_PPN, "9A", "UU-7-2021", "8 Tahun 1983"),  # v2: PPN besaran tertentu for small PKP
    (PMK_68, "1", "PMK-197-2013", None),  # v2: batasan pengusaha kecil Rp4,8 miliar
    (PMK_68, "4", "PMK-197-2013", None),  # v2: lapor untuk dikukuhkan PKP
]
# whole regulations added in v2, split like PMK 168 (no amendments)
BASE = [("PP 34/2017", "PP-34-2017"), ("PP 58/2023", "PP-58-2023")]
SOURCE_LABEL = {
    "UU-7-2021": "UU 7/2021 (HPP)",
    "UU-36-2008": "UU 36/2008",
    "UU-28-2007": "UU 28/2007",
    "PERPPU-2-2022": "Perppu 2/2022 (ditetapkan UU 6/2023)",
    "PP-20-2026": "PP 20/2026",
    "PP-55-2022": "PP 55/2022",
    "PMK-168-2023": "PMK 168/2023",
    "UU-42-2009": "UU 42/2009",
    "PMK-197-2013": "PMK 197/PMK.03/2013",
}


def _unit(regulation: str, pasal: str, bab: str, text: str, source: str) -> dict:
    return {
        "pasal_id": f"{regulation.replace(' ', '-').replace('/', '-')}:{pasal}",
        "regulation": regulation,
        "regulation_title": TITLES[regulation],
        "bab": bab,
        "pasal": pasal,
        "text": text,
        "source": source,
        "verified": "false",
        "notes": "",
    }


def _doc(stem: str) -> str:
    return body(clean(pdf_text(stem)))


def gap_notes(units: list[dict]) -> None:
    """A heading lost to OCR merges two pasal; flag the survivor so the split happens during verification."""
    for prev, cur in zip(units, units[1:]):
        missing = range(pasal_key(prev["pasal"])[0] + 1, pasal_key(cur["pasal"])[0])
        if missing:
            nums = ", ".join(map(str, missing))
            prev["notes"] = f"PARSER: judul Pasal {nums} tidak terdeteksi di PDF; teksnya kemungkinan tergabung di pasal ini"


def build_corpus() -> list[dict]:
    pmk = split_pasal(_doc("PMK-168-2023"))
    gap_notes(pmk)
    units = [{**_unit("PMK 168/2023", u["pasal"], u["bab"], u["text"], "PMK 168/2023"), "notes": u.get("notes", "")} for u in pmk]

    # PP 55/2022 consolidated with PP 20/2026 Pasal I: 20A inserted, 56-58 replaced, 59 deleted
    pp20 = _doc("PP-20-2026")
    pp55_list = split_pasal(_doc("PP-55-2022"))
    gap_notes(pp55_list)
    pp55 = {u["pasal"]: u for u in pp55_list}
    for p in ("56", "57", "58"):
        pp55[p] = {**pp55[p], "text": extract_amended(pp20, p), "source": "PP 20/2026"}
    pp55["20A"] = {"pasal": "20A", "bab": pp55["20"]["bab"], "text": extract_amended(pp20, "20A"), "source": "PP 20/2026"}
    del pp55["59"]
    for p in sorted(pp55, key=pasal_key):
        u = pp55[p]
        unit = _unit("PP 55/2022", p, u["bab"], u["text"], u.get("source", "PP 55/2022"))
        units.append({**unit, "notes": u.get("notes", "")})
    units.append(_unit("PP 20/2026", "II", "", roman_pasal(pp20, "II"), "PP 20/2026"))

    for regulation, pasal, stem, segment in CONSOLIDATED:
        text = _doc(stem)
        if segment:
            text = omnibus_segment(text, segment)
        # bab is left empty: amending laws don't carry the base law's BAB; filled in during verification
        units.append(_unit(regulation, pasal, "", extract_amended(text, pasal), SOURCE_LABEL[stem]))
    for regulation, stem in BASE:
        found = split_pasal(_doc(stem))
        gap_notes(found)
        units += [{**_unit(regulation, u["pasal"], u["bab"], u["text"], regulation), "notes": u.get("notes", "")} for u in found]
    return units


# ---------------------------------------------------------------- verification CSV


def export_csv(units: list[dict], path: Path = VERIFY_CSV) -> dict:
    """Write the verification CSV without destroying manual work: rows already marked verified=true
    are kept exactly as they are (even if the parser no longer produces them); unverified rows are
    regenerated but keep their notes."""
    old: dict[str, dict] = {}
    if path.exists():
        with path.open(encoding="utf-8-sig", newline="") as f:
            old = {r["pasal_id"]: r for r in csv.DictReader(f)}
    rows, seen = [], set()
    for u in units:
        prev = old.get(u["pasal_id"])
        if prev and prev["verified"].strip().lower() == "true":
            rows.append(prev)
        else:
            kept_note = prev["notes"] if prev and not prev["notes"].startswith("PARSER:") else ""  # PARSER notes are regenerated
            rows.append({**u, "notes": kept_note or u["notes"]})
        seen.add(u["pasal_id"])
    kept = [r for pid, r in old.items() if pid not in seen and r["verified"].strip().lower() == "true"]
    rows += kept
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        w.writeheader()
        w.writerows({k: r.get(k, "") for k in CSV_COLUMNS} for r in rows)
    return {
        "rows": len(rows),
        "new": len(seen - old.keys()),
        "dropped_unverified": len([p for p, r in old.items() if p not in seen and r not in kept]),
        "kept_verified_orphans": len(kept),
    }


if __name__ == "__main__":
    cmd = sys.argv[1:]
    if cmd == ["catalog"]:
        print(build_catalog())
    elif cmd == ["export"]:
        print(export_csv(build_corpus()))
    else:
        sys.exit("usage: python -m pasalcite.data [catalog|export]")
