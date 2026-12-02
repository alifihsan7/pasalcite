"""M3: chunking, indexing and retrieval.

Every chunk keeps the list of pasal it contains, so a retrieved chunk can be scored against gold pasal no
matter how it was cut. A pasal chunk covers exactly one pasal; a fixed-size chunk covers every pasal it
overlaps, ordered by how many of its words belong to each.
"""

import csv
import hashlib
import os
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from pasalcite.config import Experiment
from pasalcite.data import ROOT, VERIFY_CSV

CACHE = ROOT / "data" / "cache"


@dataclass
class Chunk:
    id: int
    text: str  # what gets embedded / BM25-indexed
    pasal_ids: list[str]  # pasal this chunk contains, main one first
    regulation: str
    meta: dict = field(default_factory=dict)


def load_pasal(path: Path = VERIFY_CSV) -> list[dict]:
    """All pasal in CSV order (reading order within each regulation). Unverified rows are indexed too;
    only the eval set is limited to verified pasal."""
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def breadcrumb(row: dict) -> str:
    parts = [f"{row['regulation']} tentang {row['regulation_title']}".strip()]
    if row["bab"]:
        parts.append(row["bab"])
    parts.append(f"Pasal {row['pasal']}")
    return " > ".join(parts)


def pasal_chunks(rows: list[dict], with_breadcrumb: bool) -> list[Chunk]:
    out = []
    for i, r in enumerate(rows):
        text = f"{breadcrumb(r)}\n{r['text']}" if with_breadcrumb else r["text"]
        out.append(Chunk(i, text, [r["pasal_id"]], r["regulation"]))
    return out


def fixed_chunks(rows: list[dict], size: int, overlap: int) -> list[Chunk]:
    """Sliding windows of `size` words with `overlap` words shared, cut per regulation, blind to pasal
    boundaries. The "Pasal N" heading stays in the text, as it is in the source document."""
    if not 0 <= overlap < size:
        raise ValueError("need 0 <= overlap < size")
    by_reg: dict[str, list[tuple[str, str]]] = {}  # regulation -> [(word, owning pasal_id)]
    for r in rows:
        words = by_reg.setdefault(r["regulation"], [])
        words += [(w, r["pasal_id"]) for w in f"Pasal {r['pasal']}\n{r['text']}".split()]
    out = []
    for reg, words in by_reg.items():
        start = 0
        while True:
            window = words[start:start + size]
            owners = [p for p, _ in Counter(p for _, p in window).most_common()]
            out.append(Chunk(len(out), " ".join(w for w, _ in window), owners, reg))
            if start + size >= len(words):
                break
            start += size - overlap
    return out


def build_chunks(exp: Experiment, rows: list[dict]) -> list[Chunk]:
    c = exp.chunking
    if c.strategy == "pasal":
        return pasal_chunks(rows, c.breadcrumb)
    return fixed_chunks(rows, c.size, c.overlap)


# ---------------------------------------------------------------- embedding


class Embedder:
    """sentence-transformers model with an on-disk cache keyed by text hash, so rerunning an
    experiment only embeds new text."""

    def __init__(self, model: str):
        self.model_name = model
        self._model = None
        self._path = CACHE / f"emb_{re.sub(r'[^A-Za-z0-9]+', '_', model)}.npz"
        self._cache: dict[str, np.ndarray] = dict(np.load(self._path)) if self._path.exists() else {}

    def _encode(self, texts: list[str]) -> np.ndarray:
        if self._model is None:
            from sentence_transformers import SentenceTransformer  # heavy import, only when needed

            # a manually downloaded copy in models/<name> wins over the HF Hub (slow, flaky downloads here)
            local = ROOT / "models" / self.model_name.split("/")[-1]
            has_weights = any((local / w).exists() for w in ("model.safetensors", "pytorch_model.bin"))
            self._model = SentenceTransformer(str(local) if has_weights else self.model_name)
        return self._model.encode(texts, normalize_embeddings=True, batch_size=8, show_progress_bar=len(texts) > 20)

    def embed(self, texts: list[str]) -> np.ndarray:
        keys = [hashlib.sha1(t.encode("utf-8")).hexdigest() for t in texts]
        missing = sorted({k: t for k, t in zip(keys, texts) if k not in self._cache}.items())
        if missing:
            for (k, _), vec in zip(missing, self._encode([t for _, t in missing])):
                self._cache[k] = vec
            CACHE.mkdir(parents=True, exist_ok=True)
            np.savez(self._path, **self._cache)
        return np.stack([self._cache[k] for k in keys])


# ---------------------------------------------------------------- retrieval


def tokenize(text: str) -> list[str]:
    # shortcut: no Indonesian stemming or stopword list; add one if BM25 misses inflected forms
    return re.findall(r"\w+", text.lower())


def rrf(rankings: list[list[int]], k: int) -> list[int]:
    """Reciprocal Rank Fusion: score(d) = sum over rankings of 1 / (k + rank), rank starting at 1."""
    score: dict[int, float] = {}
    for ranking in rankings:
        for rank, doc in enumerate(ranking, 1):
            score[doc] = score.get(doc, 0.0) + 1.0 / (k + rank)
    return sorted(score, key=lambda d: (-score[d], d))


class Retriever:
    def __init__(self, exp: Experiment, chunks: list[Chunk], embedder: Embedder | None = None):
        from qdrant_client import QdrantClient, models

        self.exp, self.chunks = exp, chunks
        self.embedder = embedder or Embedder(exp.embedding.model)
        vectors = self.embedder.embed([c.text for c in chunks])
        # QDRANT_URL points at the compose service; without it Qdrant runs in-process
        url = os.environ.get("QDRANT_URL")
        self.client = QdrantClient(url=url) if url else QdrantClient(location=":memory:")
        self.collection = f"pasalcite_{exp.name}"
        if self.client.collection_exists(self.collection):
            self.client.delete_collection(self.collection)
        self.client.create_collection(
            self.collection, vectors_config=models.VectorParams(size=vectors.shape[1], distance=models.Distance.COSINE)
        )
        self.client.upsert(
            self.collection,
            points=[models.PointStruct(id=c.id, vector=v.tolist(), payload={"pasal_ids": c.pasal_ids})
                    for c, v in zip(chunks, vectors)],
        )
        self.bm25 = None
        if exp.retrieval.mode == "hybrid":
            from rank_bm25 import BM25Okapi

            self.bm25 = BM25Okapi([tokenize(c.text) for c in chunks])

    def _dense(self, query: str, n: int) -> list[int]:
        vec = self.embedder.embed([query])[0]
        hits = self.client.query_points(self.collection, query=vec.tolist(), limit=n).points
        return [h.id for h in hits]

    def _bm25(self, query: str, n: int) -> list[int]:
        scores = self.bm25.get_scores(tokenize(query))
        return [int(i) for i in np.argsort(-scores, kind="stable")[:n]]

    def search(self, query: str, k: int | None = None) -> list[Chunk]:
        k = k or self.exp.retrieval.top_k
        if self.exp.retrieval.mode == "dense":
            ids = self._dense(query, k)
        else:  # hybrid: fuse full rankings so a chunk found by only one side still gets a score
            n = len(self.chunks)
            ids = rrf([self._dense(query, n), self._bm25(query, n)], self.exp.retrieval.rrf_k)[:k]
        return [self.chunks[i] for i in ids]
