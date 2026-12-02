import numpy as np

from pasalcite.config import load_experiment
from pasalcite.retrieval import Retriever, fixed_chunks, pasal_chunks, rrf
from pasalcite.retrieval_eval import score

ROWS = [
    {"pasal_id": "A:1", "regulation": "A", "regulation_title": "Pajak", "bab": "BAB I UMUM", "pasal": "1",
     "text": "satu dua tiga empat"},
    {"pasal_id": "A:2", "regulation": "A", "regulation_title": "Pajak", "bab": "", "pasal": "2",
     "text": "lima enam"},
    {"pasal_id": "B:1", "regulation": "B", "regulation_title": "Lain", "bab": "", "pasal": "1", "text": "tujuh"},
]


def test_pasal_chunks_and_breadcrumb():
    plain, crumb = pasal_chunks(ROWS, False), pasal_chunks(ROWS, True)
    assert [c.pasal_ids for c in plain] == [["A:1"], ["A:2"], ["B:1"]]
    assert plain[0].text == "satu dua tiga empat"
    assert crumb[0].text.startswith("A tentang Pajak > BAB I UMUM > Pasal 1\n")
    assert crumb[1].text.startswith("A tentang Pajak > Pasal 2\n")  # empty bab is skipped


def test_fixed_chunks_overlap_and_never_cross_regulations():
    chunks = fixed_chunks(ROWS, size=4, overlap=1)
    # A: "Pasal 1 satu dua tiga empat Pasal 2 lima enam" = 10 words -> windows at 0, 3, 6
    assert [c.text for c in chunks if c.regulation == "A"] == [
        "Pasal 1 satu dua", "dua tiga empat Pasal", "Pasal 2 lima enam"]
    assert chunks[1].pasal_ids == ["A:1", "A:2"]  # majority owner first
    assert [c.text for c in chunks if c.regulation == "B"] == ["Pasal 1 tujuh"]


def test_rrf_rewards_agreement():
    assert rrf([[1, 2], [2, 3]], k=60)[0] == 2  # in both lists beats top of one


def test_score_counts_any_chunk_that_contains_gold():
    s = score([["X"], ["A:1", "A:2"], ["Y"]], [10, 20, 30], {"A:2", "B:1"})
    assert s["hit@1"] == 0 and s["hit@3"] == 1 and s["recall@3"] == 0.5 and s["mrr@10"] == 0.5
    assert s["words@5"] == 60


class FakeEmbedder:
    """Bag-of-words vectors, enough to check the plumbing without a model download."""
    vocab = "satu dua tiga empat lima enam tujuh pasal".split()

    def embed(self, texts):
        v = np.array([[t.lower().split().count(w) for w in self.vocab] for t in texts], dtype=float) + 1e-3
        return v / np.linalg.norm(v, axis=1, keepdims=True)


def test_retriever_dense_and_hybrid(monkeypatch):
    monkeypatch.delenv("QDRANT_URL", raising=False)
    for name in ("pasal_dense", "pasal_hybrid"):
        exp = load_experiment(name)
        chunks = pasal_chunks(ROWS, exp.chunking.breadcrumb)
        r = Retriever(exp, chunks, FakeEmbedder())
        assert r.search("lima enam", k=1)[0].pasal_ids == ["A:2"]
