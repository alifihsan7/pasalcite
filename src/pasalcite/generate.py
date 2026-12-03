"""M4: answer a question from retrieved pasal, with citations, or abstain.

The model replies in JSON: {"answer": str, "citations": [{"pasal_id", "ayat"}], "abstain": bool}.
Citations must use the pasal_id labels shown in the context, so they can be scored exactly.
"""

import json
import re

from pasalcite import calculator
from pasalcite.config import Experiment
from pasalcite.llm import chat
from pasalcite.retrieval import Chunk

ID_FORMAT = ("PP-55-2022:<n>, PP-20-2026:<n>, PP-34-2017:<n>, PP-58-2023:<n>, UU-PPh:<n>, UU-KUP:<n>, UU-PPN:<n>, "
             "PMK-168-2023:<n>, PMK-68-2010:<n>")

RULES = """Balas HANYA dengan JSON:
{"answer": "...", "citations": [{"pasal_id": "PP-55-2022:56", "ayat": "2"}], "abstain": false}
- Setiap pernyataan dalam answer harus didukung pasal yang disebut di citations.
- ayat ditulis tanpa kurung ("2", "1a"), atau null kalau tidak spesifik.
- Kalau jawabannya tidak ada, jangan menebak: abstain true, citations kosong, dan answer menjelaskan
  singkat bahwa informasinya tidak diatur di peraturan yang tersedia.
- Untuk hitungan, tulis langkah dan angka akhirnya."""

SYSTEM_RAG = f"""Kamu asisten pajak Indonesia untuk freelancer dan UMKM.
Jawab HANYA berdasarkan potongan peraturan di KONTEKS, bukan dari pengetahuan umum.
pasal_id di citations harus persis salah satu ID pada label [Sumber: ...] di KONTEKS.
{RULES}"""

SYSTEM_NO_RETRIEVAL = f"""Kamu asisten pajak Indonesia untuk freelancer dan UMKM.
Jawab hanya berdasarkan peraturan ini: PP 55/2022 (sebagaimana diubah PP 20/2026), PP 20/2026, PP 34/2017,
PP 58/2023, UU PPh, UU KUP, UU PPN, PMK 168/2023, dan PMK 68/2010 (sebagaimana diubah PMK 197/2013).
Kalau pertanyaannya tidak diatur di peraturan tersebut, abstain.
Tulis pasal_id dengan format: {ID_FORMAT}.
{RULES}"""


CALC_RULES = "KALKULATOR yang tersedia:\n" + "\n".join(f"- {d}" for _, d in calculator.CALCULATORS.values()) + """
Kalau pertanyaan butuh hitungan yang bisa dikerjakan KALKULATOR, balas dulu HANYA
{"calls": [{"name": "ptkp", "args": {"kawin": true, "tanggungan": 1}}]}
lalu tunggu HASIL KALKULATOR. Angka hasil hitungan di answer harus diambil dari HASIL KALKULATOR, jangan
menghitung sendiri. pasal_id pada "dasar" kalkulator boleh dikutip di citations."""

CALC_FOLLOWUP = "HASIL KALKULATOR:\n{results}\n\nSekarang tulis jawaban akhir dalam format JSON jawaban di atas."
CALC_ROUNDS = 3  # chained calculations (PTKP, then Pasal 17 on the PKP) need more than one round
CALC_GAVE_UP = "Hitungannya tidak selesai dalam batas langkah kalkulator, jadi sistem tidak memberi jawaban."


def context_block(chunks: list[Chunk]) -> str:
    return "\n\n".join(f"[Sumber: {', '.join(c.pasal_ids)}]\n{c.text}" for c in chunks)


def messages(question: str, chunks: list[Chunk] | None, with_calculator: bool = False) -> list[dict]:
    calc = f"\n{CALC_RULES}" if with_calculator else ""
    if chunks is None:
        return [{"role": "system", "content": SYSTEM_NO_RETRIEVAL + calc}, {"role": "user", "content": question}]
    user = f"KONTEKS:\n{context_block(chunks)}\n\nPERTANYAAN: {question}"
    return [{"role": "system", "content": SYSTEM_RAG + calc}, {"role": "user", "content": user}]


def requested_calls(raw: str) -> list[dict]:
    """The {"calls": [...]} request of the first turn, or [] when the model answered directly."""
    match = re.search(r"\{.*\}", raw, re.S)
    try:
        calls = json.loads(match.group(0) if match else raw).get("calls")
    except (json.JSONDecodeError, AttributeError):
        return []
    return [c for c in calls if isinstance(c, dict)][:4] if isinstance(calls, list) else []


def parse(raw: str) -> dict:
    """Lenient JSON parse. A reply that is not JSON at all becomes an answer with no citations."""
    match = re.search(r"\{.*\}", raw, re.S)
    try:
        data = json.loads(match.group(0) if match else raw)
    except json.JSONDecodeError:
        return {"answer": raw.strip(), "citations": [], "abstain": False, "parse_error": True}
    cites = []
    for c in data.get("citations") or []:
        if isinstance(c, dict) and c.get("pasal_id"):
            ayat = c.get("ayat")
            ayat = str(ayat).strip("() ") if ayat not in (None, "", "null") else None
            cites.append({"pasal_id": str(c["pasal_id"]).strip(), "ayat": ayat})
    return {"answer": str(data.get("answer", "")).strip(), "citations": cites,
            "abstain": bool(data.get("abstain", False)), "parse_error": False}


def answer(question: str, exp: Experiment, chunks: list[Chunk] | None) -> dict:
    """chunks=None means no retrieval (the model answers from what it knows)."""
    msgs = messages(question, chunks, exp.llm.calculator)
    raw = chat(msgs, exp.llm.model, exp.llm.temperature)
    calls = []
    # the model asks, code computes, the model answers or asks again (e.g. PTKP first, then Pasal 17 on the PKP)
    for _ in range(CALC_ROUNDS if exp.llm.calculator else 0):
        if not (requested := requested_calls(raw)):
            break
        round_calls = [calculator.run(str(c.get("name")), c.get("args") or {}) for c in requested]
        calls += round_calls
        results = "\n\n".join(calculator.render(c) for c in round_calls)
        msgs += [{"role": "assistant", "content": raw}, {"role": "user", "content": CALC_FOLLOWUP.format(results=results)}]
        raw = chat(msgs, exp.llm.model, exp.llm.temperature)
    if exp.llm.calculator and requested_calls(raw):
        out = {"answer": CALC_GAVE_UP, "citations": [], "abstain": True, "parse_error": False}
    else:
        out = parse(raw)
    out["context"] = [c.pasal_ids for c in chunks] if chunks else []
    out["calls"] = calls
    return out
