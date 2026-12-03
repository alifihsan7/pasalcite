from fractions import Fraction

from pasalcite.ter import _words, parse, words_to_int, words_to_number


def test_number_words():
    assert words_to_int(_words("seratus dua puluh lima juta")) == 125_000_000
    assert words_to_int(_words("satu miliar empat ratus sembilan belas juta")) == 1_419_000_000
    assert words_to_int(_words("sepuluh juta lima puluh ribu")) == 10_050_000
    assert words_to_int(_words("tujuh be las")) == 17  # split word
    assert words_to_int(_words("sembilan puluh tigajuta")) == 93_000_000  # joined words
    assert words_to_number("nol koma dua lima") == Fraction(1, 4)
    assert words_to_number("satu koma tqiuh lima") == Fraction(7, 4)  # OCR typo


def test_parse_pairs_bounds_and_rates_in_order():
    text = ("LAMPIRAN\nA. TARIF EFEKTIF BULANAN KATEGORI A\n"
            "sampai dengan Rp5.400.000,00 (lima juta empat ratus ribu rupiah)\n"
            "di atas Rp5.400.000,00 (lima juta empat ratus ribu rupiah) sampai dengan Rp5.650.000,00 (lima juta enam "
            "ratus lima puluh ribu ruprah)\n0% (nol persen)\no,250/o (nol koma dua lima persen)\n"
            "di atas Rp5.650.000,00 (lima juta enam ratus lima puluh ribu rupiah)\n1% (satu persen)\n")
    tables, warnings = parse(text)
    assert tables["bulanan_A"] == [[5_400_000, "0/1"], [5_650_000, "1/4"], [None, "1/1"]]
    assert warnings == []
