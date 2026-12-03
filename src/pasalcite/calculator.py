"""M5: tax arithmetic in code, so the LLM only picks the calculation and its inputs.

Every rule is taken from a pasal in the corpus (all verified except pph21_ter: PP 58/2023 is corpus v2 and
not yet checked by hand); `basis` lists the pasal_id + ayat it comes from, so the answer
can cite them. Amounts are whole rupiah; Fraction keeps the math exact and rounding happens once, at the end.
"""

from fractions import Fraction
from math import floor

from pasalcite import ter

JUTA = 1_000_000


def rupiah(x) -> str:
    return "Rp" + f"{int(x):,}".replace(",", ".")


def _round(x: Fraction) -> int:
    return floor(x + Fraction(1, 2))  # half up, to whole rupiah


def pph_final_umkm(peredaran_bruto: int, wajib_pajak: str = "orang_pribadi") -> dict:
    """PPh final 0,5% of one tax year's gross turnover; individuals pay nothing on the first Rp500 juta."""
    bruto = int(peredaran_bruto)
    if bruto > 4_800 * JUTA:
        raise ValueError("peredaran bruto di atas Rp4,8 miliar tidak memenuhi syarat PPh final (PP 55/2022 Pasal 57)")
    if wajib_pajak not in ("orang_pribadi", "badan"):
        raise ValueError("wajib_pajak harus 'orang_pribadi' atau 'badan'")
    bebas = min(bruto, 500 * JUTA) if wajib_pajak == "orang_pribadi" else 0
    pajak = _round(Fraction(bruto - bebas) * Fraction(5, 1000))
    steps = (f"({rupiah(bruto)} - {rupiah(bebas)} tidak dikenai PPh) x 0,5% = {rupiah(pajak)}" if bebas
             else f"{rupiah(bruto)} x 0,5% = {rupiah(pajak)}")
    basis = [("PP-55-2022:56", "2"), ("PP-55-2022:57", "1")] + ([("UU-PPh:7", "2a")] if bebas else [])
    return {"result": pajak, "steps": steps, "basis": basis}


def ptkp(kawin: bool = False, tanggungan: int = 0, istri_digabung: bool = False) -> dict:
    """PTKP per year: Rp54 juta self, +Rp4,5 juta married, +Rp54 juta joint wife, +Rp4,5 juta per dependant (max 3)."""
    n = min(int(tanggungan), 3)
    parts = [("diri", 54 * JUTA)] + ([("kawin", 4_500_000)] if kawin else []) \
        + ([("isteri digabung", 54 * JUTA)] if istri_digabung else []) + ([(f"{n} tanggungan", n * 4_500_000)] if n else [])
    total = sum(v for _, v in parts)
    steps = " + ".join(f"{rupiah(v)} ({k})" for k, v in parts) + f" = {rupiah(total)}"
    if int(tanggungan) > 3:
        steps += f"; tanggungan dihitung paling banyak 3 orang, bukan {int(tanggungan)}"
    return {"result": total, "steps": steps, "basis": [("UU-PPh:7", "1")]}


LAPISAN = [(60 * JUTA, 5), (250 * JUTA, 15), (500 * JUTA, 25), (5_000 * JUTA, 30), (None, 35)]


def pph_pasal17(pkp: int, wajib_pajak: str = "orang_pribadi", hari: int | None = None) -> dict:
    """PPh on Penghasilan Kena Pajak: progressive brackets for individuals, 22% for companies.
    hari = days in a partial tax year (individuals only): tax x hari / 360."""
    asli = int(pkp)
    pkp_bulat = asli // 1000 * 1000  # ayat (4): rounded down to whole thousands
    steps, basis = [], [("UU-PPh:17", "1")]
    if pkp_bulat != asli:
        steps.append(f"PKP dibulatkan ke bawah: {rupiah(asli)} -> {rupiah(pkp_bulat)}")
        basis.append(("UU-PPh:17", "4"))
    if wajib_pajak == "badan":
        pajak = Fraction(pkp_bulat) * Fraction(22, 100)
        steps.append(f"{rupiah(pkp_bulat)} x 22% = {rupiah(_round(pajak))}")
    elif wajib_pajak == "orang_pribadi":
        pajak, bawah = Fraction(0), 0
        for atas, tarif in LAPISAN:
            lapis = (pkp_bulat if atas is None else min(pkp_bulat, atas)) - bawah
            if lapis <= 0:
                break
            pajak += Fraction(lapis * tarif, 100)
            steps.append(f"{tarif}% x {rupiah(lapis)} = {rupiah(_round(Fraction(lapis * tarif, 100)))}")
            bawah = atas or bawah
        steps.append(f"total {rupiah(_round(pajak))}")
    else:
        raise ValueError("wajib_pajak harus 'orang_pribadi' atau 'badan'")
    if hari is not None:
        if wajib_pajak != "orang_pribadi":
            raise ValueError("bagian tahun pajak (hari/360) hanya untuk orang pribadi")
        setahun = _round(pajak)
        pajak = Fraction(setahun) * Fraction(int(hari), 360)
        steps.append(f"bagian tahun pajak: {int(hari)}/360 x {rupiah(setahun)} = {rupiah(_round(pajak))}")
        basis.append(("UU-PPh:17", "5"))
    return {"result": _round(pajak), "steps": "; ".join(steps), "basis": basis}


def bunga_keterlambatan(pokok: int, suku_bunga_acuan: float, bulan: int, hari: int = 0) -> dict:
    """Late-payment interest: (reference rate + 5%) / 12 per month, part of a month counts as a full month,
    at most 24 months. suku_bunga_acuan is in percent (6 means 6%)."""
    n = int(bulan) + (1 if int(hari) > 0 else 0)
    capped = min(n, 24)
    acuan = Fraction(str(suku_bunga_acuan))
    per_bulan = (acuan + 5) / 12  # percent
    bunga = _round(Fraction(int(pokok)) * per_bulan / 100 * capped)
    steps = (f"tarif per bulan ({float(acuan):g}% + 5%) / 12 = {float(per_bulan):.4f}%; "
             f"{int(bulan)} bulan {int(hari)} hari dihitung {n} bulan" + (" (maksimal 24)" if n > 24 else "")
             + f"; {rupiah(int(pokok))} x {float(per_bulan):.4f}% x {capped} = {rupiah(bunga)}")
    return {"result": bunga, "steps": steps, "basis": [("UU-KUP:9", "2a"), ("UU-KUP:9", "2c")]}


def pph21_ter(penghasilan_bruto: int, kawin: bool = False, tanggungan: int = 0, harian: bool = False) -> dict:
    """PPh 21 withheld with the TER rate: bruto x rate. Monthly rate category from the PTKP status at the start of
    the year (A: TK/0, TK/1, K/0; B: TK/2, TK/3, K/1, K/2; C: K/3); daily rate for daily paid workers."""
    bruto, n = int(penghasilan_bruto), min(int(tanggungan), 3)
    tables = ter.load()
    if harian:
        if bruto > tables["harian"][-1][0]:
            raise ValueError("penghasilan harian di atas Rp2.500.000 tidak memakai TER harian")
        rows, label, basis = tables["harian"], "TER harian", [("PP-58-2023:2", "6")]
    else:
        kategori = "A" if (not kawin and n <= 1) or (kawin and n == 0) else "C" if kawin and n == 3 else "B"
        status = f"{'K' if kawin else 'TK'}/{n}"
        rows, label = tables[f"bulanan_{kategori}"], f"status {status} -> TER bulanan kategori {kategori}"
        basis = [("PP-58-2023:2", "4"), ("PP-58-2023:2", "5")]
    rate = next(Fraction(r) for upper, r in rows if upper is None or bruto <= upper)
    pajak = _round(Fraction(bruto) * rate / 100)
    persen = f"{float(rate):g}".replace(".", ",")
    return {"result": pajak, "steps": f"{label}; {rupiah(bruto)} x {persen}% = {rupiah(pajak)}", "basis": basis}


CALCULATORS = {
    "pph_final_umkm": (pph_final_umkm, "pph_final_umkm(peredaran_bruto, wajib_pajak='orang_pribadi'|'badan'): "
                       "PPh final 0,5% UMKM setahun, termasuk bebas Rp500 juta untuk orang pribadi"),
    "ptkp": (ptkp, "ptkp(kawin=false, tanggungan=0, istri_digabung=false): PTKP setahun"),
    "pph_pasal17": (pph_pasal17, "pph_pasal17(pkp, wajib_pajak='orang_pribadi'|'badan', hari=null): PPh atas "
                    "Penghasilan Kena Pajak setahun; hari diisi kalau hanya sebagian tahun pajak"),
    "bunga_keterlambatan": (bunga_keterlambatan, "bunga_keterlambatan(pokok, suku_bunga_acuan, bulan, hari=0): "
                            "sanksi bunga telat bayar; suku_bunga_acuan dalam persen"),
    "pph21_ter": (pph21_ter, "pph21_ter(penghasilan_bruto, kawin=false, tanggungan=0, harian=false): PPh 21 yang "
                  "dipotong dengan tarif efektif (TER) PP 58/2023; bulanan, atau harian kalau harian=true"),
}


def run(name: str, args: dict) -> dict:
    """Run one call from the LLM. Bad names or arguments come back as an error the LLM can read."""
    if name not in CALCULATORS:
        return {"name": name, "args": args, "error": f"kalkulator {name!r} tidak ada"}
    try:
        return {"name": name, "args": args, **CALCULATORS[name][0](**(args or {}))}
    except (TypeError, ValueError) as e:
        return {"name": name, "args": args, "error": str(e)}


def render(call: dict) -> str:
    if "error" in call:
        return f"[Kalkulator {call['name']}] GAGAL: {call['error']}"
    basis = ", ".join(f"{p} ayat ({a})" for p, a in call["basis"])
    return f"[Kalkulator {call['name']}, dasar: {basis}]\n{call['steps']}\nHasil: {rupiah(call['result'])}"
