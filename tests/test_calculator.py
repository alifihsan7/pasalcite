import pytest

from pasalcite.calculator import bunga_keterlambatan, pph_final_umkm, pph_pasal17, ptkp, render, run

JT = 1_000_000


def test_pph_final_umkm():
    assert pph_final_umkm(900 * JT)["result"] == 2 * JT                        # (900 - 500) x 0,5%
    assert pph_final_umkm(300 * JT)["result"] == 0
    assert pph_final_umkm(900 * JT, "badan")["result"] == 4_500_000
    with pytest.raises(ValueError):
        pph_final_umkm(5_000 * JT)


def test_ptkp_caps_dependants_at_three():
    assert ptkp()["result"] == 54 * JT
    assert ptkp(kawin=True, tanggungan=1)["result"] == 63 * JT
    assert ptkp(kawin=True, tanggungan=5)["result"] == ptkp(kawin=True, tanggungan=3)["result"] == 72 * JT


def test_pph_pasal17_brackets_rounding_and_part_year():
    assert pph_pasal17(100 * JT)["result"] == 3 * JT + 6 * JT                  # 5% x 60 + 15% x 40
    assert pph_pasal17(600 * JT)["result"] == 3 * JT + 28_500_000 + 62_500_000 + 30 * JT
    assert pph_pasal17(10_000 * JT)["result"] == 94 * JT + 1_350 * JT + 1_750 * JT
    assert pph_pasal17(50_000_999)["result"] == 2_500_000                      # 50.000.000 x 5%
    assert pph_pasal17(100 * JT, hari=180)["result"] == 4_500_000              # 9 jt x 180/360
    assert pph_pasal17(100 * JT, "badan")["result"] == 22 * JT


def test_bunga_counts_part_month_and_caps_at_24():
    assert bunga_keterlambatan(12 * JT, 7, 1, 5)["result"] == 240_000          # 12 jt x 1% x 2
    assert bunga_keterlambatan(12 * JT, 7, 30)["result"] == 12 * JT * 24 // 100


def test_run_reports_errors_instead_of_raising():
    assert "error" in run("nope", {})
    assert "error" in run("ptkp", {"anak": 2})
    assert render(run("ptkp", {"kawin": True})).endswith("Hasil: Rp58.500.000")
