from pasalcite.evalset import Question
from pasalcite.gen_eval import score
from pasalcite.generate import messages, parse
from pasalcite.retrieval import Chunk


def test_parse_handles_fences_ayat_formats_and_garbage():
    raw = '```json\n{"answer": "0,5%", "citations": [{"pasal_id": "PP-55-2022:56", "ayat": "(2)"},' \
          ' {"pasal_id": "UU-PPh:7", "ayat": null}, {"ayat": "1"}], "abstain": false}\n```'
    out = parse(raw)
    assert out["citations"] == [{"pasal_id": "PP-55-2022:56", "ayat": "2"}, {"pasal_id": "UU-PPh:7", "ayat": None}]
    assert not out["abstain"] and not out["parse_error"]
    assert parse("maaf, saya tidak tahu")["parse_error"]


def test_context_labels_every_chunk():
    msgs = messages("tarif?", [Chunk(0, "teks", ["A:1", "A:2"], "A")])
    assert "[Sumber: A:1, A:2]\nteks" in msgs[1]["content"]
    assert messages("tarif?", None)[0]["content"].startswith("Kamu asisten pajak")


def q(type="factual", cites=(("A:1", "2"), ("A:2", None))):
    return Question(id="x", question="?", gold_answer="g", type=type, source="user",
                    gold_citations=[{"pasal_id": p, "ayat": a} for p, a in cites])


def test_score_citations_and_abstention():
    out = {"citations": [{"pasal_id": "A:1", "ayat": "2"}, {"pasal_id": "Z:9", "ayat": None}],
           "abstain": False, "parse_error": False}
    s = score(q(), out, {"A:1", "A:2"})
    assert (s["cite_p"], s["cite_r"], s["ayat_r"], s["invalid_cite"]) == (0.5, 0.5, 1.0, 1.0)
    s = score(q("unanswerable", ()), {"citations": [], "abstain": True, "parse_error": False}, {"A:1"})
    assert s["abstain_ok"] == 1.0 and s["invalid_cite"] == 0.0


def test_calculator_round_trip(monkeypatch):
    from pasalcite import generate
    from pasalcite.config import load_experiment

    replies = iter(['{"calls": [{"name": "ptkp", "args": {"kawin": true}}]}',
                    '{"answer": "Rp58.500.000", "citations": [{"pasal_id": "UU-PPh:7", "ayat": "1"}], "abstain": false}'])
    seen = []
    monkeypatch.setattr(generate, "chat", lambda msgs, *a: seen.append(msgs) or next(replies))
    out = generate.answer("PTKP kawin?", load_experiment("pasal_calc"), [Chunk(0, "teks", ["UU-PPh:7"], "UU-PPh")])
    assert out["answer"] == "Rp58.500.000" and out["calls"][0]["result"] == 58_500_000
    assert "Hasil: Rp58.500.000" in seen[1][-1]["content"]
