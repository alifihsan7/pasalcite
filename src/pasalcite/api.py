"""M6: HTTP API and a one-page UI over the best dev configuration.

    uvicorn pasalcite.api:app            # PASALCITE_EXPERIMENT picks the config (default pasal_dense)
"""

import logging
import os
import re
import threading
import urllib.request
from contextlib import asynccontextmanager
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from pasalcite import calculator
from pasalcite.config import Experiment, load_experiment
from pasalcite.generate import answer

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("pasalcite")

QDRANT_URL = os.environ.get("QDRANT_URL", "http://localhost:6333")
EXPERIMENT = os.environ.get("PASALCITE_EXPERIMENT", "pasal_dense")
INDEX_HTML = Path(__file__).parent / "static" / "index.html"

@asynccontextmanager
async def lifespan(app: FastAPI):
    # load bge-m3 and index before serving, so the first question does not wait ~2 minutes
    if os.environ.get("PASALCITE_WARMUP", "1") == "1":
        get_pipeline().retriever.search("pemanasan")
    yield


app = FastAPI(title="PasalCite", lifespan=lifespan)


@dataclass
class Pipeline:
    exp: Experiment
    retriever: object  # anything with .search(question) -> list[Chunk]
    pasal: dict[str, dict]
    lock: threading.Lock


@lru_cache
def get_pipeline() -> Pipeline:
    """Built on the first request: loads bge-m3 and indexes the corpus (embeddings come from the disk cache)."""
    from pasalcite.retrieval import Retriever, build_chunks, load_pasal

    exp, rows = load_experiment(EXPERIMENT), load_pasal()
    log.info("indexing %d pasal for %s", len(rows), exp.name)
    return Pipeline(exp, Retriever(exp, build_chunks(exp, rows)), {r["pasal_id"]: r for r in rows}, threading.Lock())


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1000)


def ayat_text(text: str, ayat: str | None) -> str | None:
    """The '(ayat) ...' paragraph of a pasal, up to the next ayat."""
    if not ayat:
        return None
    m = re.search(rf"^\({re.escape(ayat)}\)\s.*?(?=^\(\w+\)\s|\Z)", text, re.M | re.S)
    return m.group(0).strip() if m else None


def citation(c: dict, pasal: dict[str, dict]) -> dict:
    row = pasal.get(c["pasal_id"])
    if row is None:  # the model named a pasal that is not in the corpus
        return {**c, "found": False}
    return {**c, "found": True, "regulation": row["regulation"], "regulation_title": row["regulation_title"],
            "pasal": row["pasal"], "verified": row["verified"].lower() == "true",
            "ayat_text": ayat_text(row["text"], c["ayat"]), "text": row["text"]}


@app.post("/ask")
def ask(req: AskRequest, p: Pipeline = Depends(get_pipeline)) -> dict:
    with p.lock:  # one in-process Qdrant/embedder; searches are fast, the LLM call below is not locked
        chunks = p.retriever.search(req.question)
    try:
        out = answer(req.question, p.exp, chunks)
    except Exception as e:  # LLM router down, quota, timeout
        log.exception("llm call failed")
        raise HTTPException(502, f"LLM tidak bisa dihubungi: {type(e).__name__}") from e
    return {
        "question": req.question,
        "answer": out["answer"],
        "abstain": out["abstain"],
        "citations": [citation(c, p.pasal) for c in out["citations"]],
        "calculations": [{**c, "rendered": calculator.render(c)} for c in out["calls"]],
        "retrieved": out["context"],
        "experiment": p.exp.name,
    }


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(INDEX_HTML)


@app.get("/health")
def health() -> dict:
    try:
        with urllib.request.urlopen(f"{QDRANT_URL}/readyz", timeout=2) as resp:
            qdrant = "ok" if resp.status == 200 else f"status {resp.status}"
    except OSError as exc:
        log.warning("qdrant unreachable: %s", exc)
        qdrant = "unreachable"
    return {"api": "ok", "qdrant": qdrant, "experiment": EXPERIMENT}
