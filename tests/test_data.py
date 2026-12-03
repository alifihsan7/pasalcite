import csv

from pasalcite.data import clean, export_csv, extract_amended, omnibus_segment, split_pasal, unwrap

PAGE_BREAK = "\nSK No 115549 A\n(3) Kepada\n3\nPRESIDEN\nREPUBLIK INDONES!A\n-48-\n"

BASE = (
    "BAB I\nKETENTUAN UMUM\nPasal 1\n(1) Satu ayat yang\nterpotong baris.\n"
    "{21 Ayat dua merujuk ke\nPasal 3\nayat (1)." + PAGE_BREAK + "(3) Kepada orang pribadi.\n"
    "Bagran Kedua\nJudul Bagian\nPasal 2\nIsi pasal dua tanpa titik\n"
    "Paragraf 1\nJudul Paragraf\nPasal 3\nIsi pasal tiga.\n"
    "BAB II\nTARIF\nPasal 2O\nTarif 0,5%.\nDitetapkan di Jakarta\npada tanggal 1\n"
)


def test_ocr_heading_variants_and_fuzzy_header():
    from pasalcite.data import is_header

    units = split_pasal(clean("BABI\nUMUM\nPasal l\nSatu.\nPasal 1 1\nSebelas.\nFRES IDEN\nPasal12\nDua belas.\nPasal L3\nTiga belas.\nPasal 16\nEnam belas.\nPasal1T\nTujuh belas.\n"))
    assert [u["pasal"] for u in units] == ["1", "11", "12", "13", "16", "17"]
    assert units[0]["bab"] == "BAB I UMUM"
    assert is_header("FRES IDEN") and is_header("FFIESIDEN") and not is_header("PRESIDEN REPUBLIK INDONESIA,")


def test_clean_removes_page_break_and_fixes_ocr():
    text = clean(BASE)
    assert "PRESIDEN" not in text and "-48-" not in text and "SK No" not in text
    assert "(2) Ayat dua" in text  # "{21" -> "(2)"
    assert "Pasal 20\n" in text  # "2O" -> "20"
    assert clean("x\nPasal II\ny") == "x\nPasal II\ny"  # roman numerals are not OCR digits
    assert clean("tanah danlatau bangunan, danf atau Pasal24 2O tahun 3O% Rp2.5OO.OO0,O0 6,25o/o lOo/o") == \
        "tanah dan/atau bangunan, dan/atau Pasal 24 20 tahun 30% Rp2.500.000,00 6,25% 10%"
    assert clean("OLEH OO PPh 21 BAB II") == "OLEH OO PPh 21 BAB II"  # no digit in the token, left alone
    assert clean("negara.\nIt\njdih.kemenkeu.go.id\n(1)\n(2)\n- 5 -\nBAB II") == "negara.\nBAB II"
    assert text.count("(3) Kepada") == 1  # catchword dropped with the page break


def test_split_pasal_headings_bab_and_noise():
    units = split_pasal(clean(BASE))
    # "Pasal 3" after a Paragraf title counts even though the previous pasal ended without a period
    assert [u["pasal"] for u in units] == ["1", "2", "3", "20"]
    # wrapped cross-reference "Pasal 3" on its own line must not open a new pasal
    assert "merujuk ke Pasal 3 ayat (1)." in units[0]["text"]
    assert units[0]["text"].startswith("(1) Satu ayat yang terpotong baris.")
    assert all("Judul" not in u["text"] for u in units)
    assert units[0]["bab"] == "BAB I KETENTUAN UMUM"
    assert units[3]["bab"] == "BAB II TARIF"
    assert units[3]["text"] == "Tarif 0,5%."  # closing "Ditetapkan di" trimmed


def test_gap_notes_flags_pasal_before_a_missing_heading():
    from pasalcite.data import gap_notes

    units = [{"pasal": "26"}, {"pasal": "28"}, {"pasal": "28A"}, {"pasal": "29"}]
    gap_notes(units)
    assert "Pasal 27" in units[0]["notes"]
    assert all("notes" not in u for u in units[1:])


def test_unwrap_keeps_list_structure():
    assert unwrap(["(1) Penghasilan", "meliputi:", "a. gaji;", "b. Undang-", "Undang lain."]) == (
        "(1) Penghasilan meliputi:\na. gaji;\nb. Undang-Undang lain."
    )


AMENDING = (
    "Beberapa ketentuan dalam Undang-Undang Nomor 6 Tahun 1983 diubah:\n"
    "1. Ketentuan Pasal 2 diubah sehingga berbunyi sebagai berikut:\nPasal 2\n(1) Teks baru dua.\n"
    "Ketentuan ayat (1) Pasal 21 diubah sehingga Pasal 21\nberbunyi sebagai berikut:\nPasal 21\n(1) Teks baru 21\n"
    "Ketentuan umum berlaku.\n"  # a content line starting with "Ketentuan" is not an instruction
    "Ketentuan ayat (2) Pasal 23\ndiubah sehingga berbunyi sebagai berikut:\nPasal 23\n(2) Dua tiga.\n"
    "3. Pasal 22 dihapus.\n"
    "Beberapa ketentuan dalam Undang-Undang Nomor T\nTahun 1983 diubah:\n"
    "1. Ketentuan Pasal 2 diubah sehingga berbunyi sebagai berikut:\nPasal 2\n(1) Teks PPh.\nPasal II\nPenutup.\n"
)


def test_extract_amended_stops_at_next_item_and_respects_segment():
    kup = omnibus_segment(AMENDING, "6 Tahun 1983")
    assert extract_amended(kup, "2") == "(1) Teks baru dua."
    # item numbers lost to OCR: the next "Ketentuan ... diubah" still ends the pasal
    assert extract_amended(kup, "21") == "(1) Teks baru 21 Ketentuan umum berlaku."
    assert extract_amended(kup, "23") == "(2) Dua tiga."
    assert extract_amended(omnibus_segment(AMENDING, "[7T] Tahun 1983"), "2") == "(1) Teks PPh."


def _unit(pid, text):
    return {"pasal_id": pid, "regulation": "X", "regulation_title": "T", "bab": "", "pasal": pid,
            "text": text, "source": "s", "verified": "false", "notes": ""}


def test_export_csv_never_overwrites_verified_rows(tmp_path):
    path = tmp_path / "pasal.csv"
    export_csv([_unit("a", "parser v1"), _unit("b", "parser v1"), _unit("c", "parser v1")], path)
    rows = list(csv.DictReader(path.open(encoding="utf-8-sig")))
    rows[0].update(text="fixed by hand", verified="true")
    rows[1].update(notes="cek angka")
    rows[2].update(verified="true")
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)

    stats = export_csv([_unit("a", "parser v2"), _unit("b", "parser v2")], path)  # "c" no longer produced
    out = {r["pasal_id"]: r for r in csv.DictReader(path.open(encoding="utf-8-sig"))}
    assert out["a"]["text"] == "fixed by hand"  # verified row frozen
    assert out["b"]["text"] == "parser v2" and out["b"]["notes"] == "cek angka"  # regenerated, notes kept
    assert "c" in out  # verified orphan is never dropped
    assert stats == {"rows": 3, "new": 0, "dropped_unverified": 0, "kept_verified_orphans": 1}


def test_export_csv_drops_stale_parser_notes(tmp_path):
    path = tmp_path / "pasal.csv"
    export_csv([{**_unit("a", "merged"), "notes": "PARSER: judul Pasal 2 tidak terdeteksi"}], path)
    export_csv([_unit("a", "split")], path)  # the parser now finds the heading
    assert next(csv.DictReader(path.open(encoding="utf-8-sig")))["notes"] == ""
