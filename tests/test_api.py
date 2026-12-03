import threading

from fastapi.testclient import TestClient

from pasalcite import api
from pasalcite.calculator import run
from pasalcite.config import load_experiment
from pasalcite.retrieval import Chunk

PASAL = {"UU-PPh:7": {"pasal_id": "UU-PPh:7", "regulation": "UU PPh", "regulation_title": "UU PPh", "pasal": "7",
                      "verified": "true", "text": "(1) PTKP paling sedikit:\na. Rp54.000.000,00\n(2) Penerapan ...\n(2a) Bebas Rp500 juta."}}


class FakeRetriever:
    def search(self, q):
        return [Chunk(0, "teks", ["UU-PPh:7"], "UU PPh")]


def client(monkeypatch, out):
    monkeypatch.setattr(api, "answer", lambda q, exp, chunks: out)
    api.app.dependency_overrides[api.get_pipeline] = lambda: api.Pipeline(
        load_experiment("pasal_calc"), FakeRetriever(), PASAL, threading.Lock())
    return TestClient(api.app)


def test_ask_returns_ayat_text_calculation_and_flags_unknown_pasal(monkeypatch):
    out = {"answer": "Rp54 juta", "abstain": False, "context": [["UU-PPh:7"]], "calls": [run("ptkp", {})],
           "citations": [{"pasal_id": "UU-PPh:7", "ayat": "2a"}, {"pasal_id": "UU-X:1", "ayat": None}]}
    r = client(monkeypatch, out).post("/ask", json={"question": "PTKP berapa?"})
    assert r.status_code == 200
    body = r.json()
    assert body["citations"][0]["ayat_text"] == "(2a) Bebas Rp500 juta."
    assert body["citations"][0]["verified"] and not body["citations"][1]["found"]
    assert body["calculations"][0]["rendered"].endswith("Hasil: Rp54.000.000")


def test_ask_rejects_empty_question_and_reports_llm_failure(monkeypatch):
    c = client(monkeypatch, None)
    assert c.post("/ask", json={"question": ""}).status_code == 422

    def boom(*a):
        raise TimeoutError

    monkeypatch.setattr(api, "answer", boom)
    assert c.post("/ask", json={"question": "PTKP berapa?"}).status_code == 502


def test_index_page_is_served():
    assert "PasalCite" in TestClient(api.app).get("/").text


def teardown_function():
    api.app.dependency_overrides.clear()
