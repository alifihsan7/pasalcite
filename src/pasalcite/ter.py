"""TER rate tables (tarif efektif rata-rata PPh 21) from the lampiran of PP 58/2023, for the calculator.

The OCR of the table digits is poor ("o,250/o", "RpIO.TOO.OOO,OO"), but every bound and rate is also written in
words ("(nol koma dua lima persen)"). Values are read from the words; the digits only cross-check them, and the
table must be continuous: each row starts where the previous one ended.
"""

import difflib
import json
import re
import sys
from fractions import Fraction

from pasalcite.data import ROOT, clean, pdf_text

TER_JSON = ROOT / "data" / "ter.json"
SECTIONS = {"A": "bulanan_A", "B": "bulanan_B", "C": "bulanan_C", "D": "harian"}

_UNITS = {"nol": 0, "satu": 1, "dua": 2, "tiga": 3, "empat": 4, "lima": 5, "enam": 6, "tujuh": 7, "delapan": 8,
          "sembilan": 9, "sepuluh": 10, "sebelas": 11, "seratus": 100, "seribu": 1000}
_MULT = {"belas": None, "puluh": 10, "ratus": 100, "ribu": 1_000, "juta": 1_000_000, "miliar": 1_000_000_000}
_VOCAB = list(_UNITS) + list(_MULT) + ["koma"]


def _words(text: str) -> list[str]:
    """OCR-tolerant tokens: "Iima" -> lima, "tqiuh" -> tujuh. A token that matches nothing raises."""
    text = re.sub(r"(?<=[A-Za-z])[.,'](?=[A-Za-z])", "", text)  # "empa.t"
    out, toks = [], re.findall(r"[A-Za-z]+", text.replace("I", "l").lower())
    i = 0
    while i < len(toks):
        m = _match(toks[i])
        if not m and i + 1 < len(toks):  # a word split in two: "be las"
            m = _match(toks[i] + toks[i + 1])
            i += bool(m)
        if not m:
            raise ValueError(f"unknown number word {toks[i]!r} in {text!r}")
        out += m
        i += 1
    return out


def _match(tok: str) -> list[str]:
    """Exact word, two joined words ("tigajuta"), or a close typo of the same length ("tqjuh", "aeratus")."""
    if tok in _VOCAB:
        return [tok]
    for k in range(2, len(tok) - 1):
        if tok[:k] in _VOCAB and tok[k:] in _VOCAB:
            return [tok[:k], tok[k:]]
    close = [w for w in difflib.get_close_matches(tok, _VOCAB, n=3, cutoff=0.6) if abs(len(w) - len(tok)) <= 2]
    return close[:1]


def words_to_int(ws: list[str]) -> int:
    total, cur, last = 0, 0, 0
    for w in ws:
        if w in _UNITS:
            cur, last = cur + _UNITS[w], _UNITS[w]
        elif w == "belas":
            cur += 10
        elif w in ("puluh", "ratus"):  # multiplies only the unit before it: seratus dua puluh = 100 + 2*10
            cur += last * (_MULT[w] - 1)
        else:  # ribu, juta, miliar close a group
            total, cur = total + (cur or 1) * _MULT[w], 0
    return total + cur


def words_to_number(text: str) -> Fraction:
    """ "satu koma tujuh lima" -> 1.75: after koma, digits are read one by one."""
    ws = _words(text)
    whole, _, frac = (ws[: ws.index("koma")], None, ws[ws.index("koma") + 1 :]) if "koma" in ws else (ws, None, [])
    digits = "".join(str(_UNITS[w]) for w in frac)
    return words_to_int(whole) + (Fraction(int(digits), 10 ** len(digits)) if digits else 0)


def _digits(s: str) -> str:
    return s.translate(str.maketrans("OoIlLTSt", "00111751"))


def parse(text: str) -> tuple[dict, list[str]]:
    """Lampiran text -> {section: [[upper bound or None, rate in percent as "a/b"], ...]} and cross-check warnings."""
    lam = text[text.index("LAMPIRAN"):]
    heads = list(re.finditer(r"(?m)^\s*([A-D])\.\s*TARIF\s*EFEKTIF", lam))
    tables, warnings = {}, []
    for h, nxt in zip(heads, heads[1:] + [None]):
        sec, name = re.sub(r"\s+", " ", lam[h.end(): nxt.start() if nxt else None]), h.group(1)
        # the two columns come out of order on some pages, so bounds and rates are read as two ordered lists
        uppers, prev = [], 0
        for m in re.finditer(r"(di atas|sampai dengan) Rp\s?([\w., ]+?) [({f]([^(){}]*?)ru\w+[)}]", sec):  # brackets read as "f", "{", "}"
            digits = _digits(m.group(2).replace(" ", "")).split(",")[0]  # "Rp9 10.000.000,00"
            try:
                value = words_to_int(_words(m.group(3)))
                if digits.replace(".", "") != str(value):
                    warnings.append(f"{name}: amount digits {m.group(2)!r} vs words {value}")
            except ValueError:  # words garbled beyond matching: digits only if they form a clean amount
                if not re.fullmatch(r"\d{1,3}(\.\d{3})+", digits):
                    raise
                value = int(digits.replace(".", ""))
                warnings.append(f"{name}: words {m.group(3)!r} unreadable, used digits {value}")
            if m.group(1) == "di atas":
                if value != prev:
                    raise ValueError(f"section {name}: row above {value} does not continue from {prev}")
                uppers.append(None)  # stays None if no "sampai dengan" closes it (last row)
            else:
                if not uppers or uppers[-1] is not None:
                    uppers.append(None)  # first row has no "di atas"
                uppers[-1] = prev = value
        rates = []
        for m in re.finditer(r"(\S+) [({]([^(){}]*?)persen\s?[)}Il1]", sec):  # ")" read as "I"
            pct = words_to_number(m.group(2))
            seen = re.sub(r"(0?/[o0]|y[o0]|%).*$", "", _digits(m.group(1)))
            if not re.fullmatch(r"\d+(,\d+)?", seen) or float(seen.replace(",", ".")) != float(pct):
                warnings.append(f"{name}: rate digits {m.group(1)!r} vs words {float(pct):g}%")
            rates.append(pct)
        open_end = name != "D"  # the daily table stops at Rp2,5 juta; above that TER does not apply
        if len(rates) != len(uppers) or (uppers[-1] is None) != open_end or None in uppers[:-1]:
            raise ValueError(f"section {name}: {len(uppers)} bounds, {len(rates)} rates")
        if any(a >= b for a, b in zip(rates, rates[1:])) or any(a >= b for a, b in zip(uppers, uppers[1:]) if b):
            raise ValueError(f"section {name}: rates or bounds are not increasing")
        tables[SECTIONS[name]] = [[u, f"{r.numerator}/{r.denominator}"] for u, r in zip(uppers, rates)]
    return tables, warnings


def build() -> dict:
    tables, warnings = parse(clean(pdf_text("PP-58-2023")))
    TER_JSON.write_text(json.dumps({"source": "PP 58/2023, Lampiran huruf A-D", **tables}, indent=1), encoding="utf-8")
    return {k: len(v) for k, v in tables.items()} | {"digit_mismatches": warnings}


def load() -> dict:
    return json.loads(TER_JSON.read_text(encoding="utf-8"))


if __name__ == "__main__":
    if sys.argv[1:] != ["build"]:
        sys.exit("usage: python -m pasalcite.ter build")
    print(json.dumps(build(), indent=1, ensure_ascii=False))
