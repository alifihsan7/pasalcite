"""M3: retrieval metrics per experiment, scored at pasal level.

A gold pasal counts as retrieved at k when any of the top-k chunks contains it. k counts chunks, not
pasal, so every strategy hands the same number of chunks to the LLM; `words@5` shows what that costs.
Unanswerable questions have no gold pasal and are left to M4 (abstention).

    python -m pasalcite.retrieval_eval [dev|test] [experiment ...]
"""

import json
import sys
from statistics import mean

from pasalcite.config import list_experiments, load_experiment
from pasalcite.data import ROOT
from pasalcite.evalset import load_questions
from pasalcite.retrieval import Embedder, Retriever, build_chunks, load_pasal

KS = (1, 3, 5, 10)
RESULTS = ROOT / "results"


def score(ranked: list[list[str]], words: list[int], gold: set[str]) -> dict:
    """ranked[i] = pasal ids in the i-th retrieved chunk."""
    out = {}
    for k in KS:
        found = gold & {p for chunk in ranked[:k] for p in chunk}
        out[f"hit@{k}"] = float(bool(found))
        out[f"recall@{k}"] = len(found) / len(gold)
    first = next((i for i, chunk in enumerate(ranked, 1) if gold & set(chunk)), None)
    out["mrr@10"] = 1 / first if first else 0.0
    out["words@5"] = sum(words[:5])
    return out


def run(name: str, questions, rows, embedders: dict) -> dict:
    exp = load_experiment(name)
    chunks = build_chunks(exp, rows)
    model = exp.embedding.model
    retriever = Retriever(exp, chunks, embedders.setdefault(model, Embedder(model)))
    per_q = []
    for q in questions:
        hits = retriever.search(q.question, k=max(KS))
        gold = {c.pasal_id for c in q.gold_citations}
        s = score([c.pasal_ids for c in hits], [len(c.text.split()) for c in hits], gold)
        per_q.append({"id": q.id, "type": q.type, "gold": sorted(gold),
                      "retrieved": [c.pasal_ids[0] for c in hits], **s})
    metrics = {m: round(mean(r[m] for r in per_q), 3) for m in per_q[0] if m not in ("id", "type", "gold", "retrieved")}
    return {"experiment": name, "n_chunks": len(chunks), "n_questions": len(per_q), "metrics": metrics,
            "config": exp.model_dump(), "per_question": per_q}


def table(results: list[dict]) -> str:
    cols = ["hit@1", "hit@5", "recall@5", "recall@10", "mrr@10", "words@5"]
    lines = ["| experiment | chunks | " + " | ".join(cols) + " |", "|---" * (len(cols) + 2) + "|"]
    for r in results:
        m = r["metrics"]
        lines.append(f"| {r['experiment']} | {r['n_chunks']} | " + " | ".join(f"{m[c]:g}" for c in cols) + " |")
    return "\n".join(lines)


def main(split: str, names: list[str]) -> None:
    questions, errors = load_questions()
    if errors:
        sys.exit("\n".join(errors))
    questions = [q for q in questions if q.split == split and q.type != "unanswerable"]
    if not questions:
        sys.exit(f"no answerable {split} questions; run `make eval-split` first")
    rows, embedders = load_pasal(), {}
    names = names or [n for n in list_experiments() if load_experiment(n).retrieval.mode != "none"]
    results = [run(n, questions, rows, embedders) for n in names]
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / f"retrieval_{split}.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    md = f"Retrieval on {split} ({len(questions)} answerable questions)\n\n{table(results)}\n"
    (RESULTS / f"retrieval_{split}.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    args = sys.argv[1:]
    split = args.pop(0) if args and args[0] in ("dev", "test") else "dev"
    main(split, args)
