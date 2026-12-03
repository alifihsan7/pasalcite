"""M4: RAGAS faithfulness of the answers in results/generation_<split>.json.

Faithfulness = share of the answer's statements that the retrieved context supports (RAGAS splits the
answer into statements, then checks each one with NLI). Only answers that were given (not abstained) and
had a context are scored, so no_retrieval is skipped. Retrieval is rerun to get the chunk text; it is
deterministic, so the context is the same one the LLM saw.

    python -m pasalcite.ragas_eval [dev|test]
"""

import asyncio
import json
import math
import sys
from statistics import mean

from pasalcite.calculator import render
from pasalcite.config import load_experiment
from pasalcite.data import ROOT
from pasalcite.evalset import load_questions
from pasalcite.llm import _env
from pasalcite.retrieval import Embedder, Retriever, build_chunks, load_pasal
from pasalcite.retrieval_eval import RESULTS


def make_metric(model: str):
    from openai import AsyncOpenAI
    from ragas.cache import DiskCacheBackend
    from ragas.llms import llm_factory
    from ragas.metrics.collections import Faithfulness

    env = _env()
    client = AsyncOpenAI(base_url=env["LLM_BASE_URL"], api_key=env["LLM_API_KEY"])
    cache = DiskCacheBackend(cache_dir=str(ROOT / "data" / "cache" / "ragas"))
    return Faithfulness(llm=llm_factory(model, client=client, cache=cache))


async def score_all(metric, items: list[dict], workers: int = 4) -> list[float]:
    sem = asyncio.Semaphore(workers)

    async def one(it):
        async with sem:
            try:
                r = await metric.ascore(user_input=it["question"], response=it["answer"],
                                        retrieved_contexts=it["contexts"])
                return r.value
            except Exception as e:  # one bad structured-output reply should not sink the run
                print(f"  {it['id']}: {type(e).__name__}: {str(e)[:120]}")
                return float("nan")

    return await asyncio.gather(*(one(it) for it in items))


def main(split: str) -> None:
    gen = json.loads((RESULTS / f"generation_{split}.json").read_text(encoding="utf-8"))
    questions = {q.id: q for q in load_questions()[0]}
    rows, embedders, out = load_pasal(), {}, []
    for res in gen:
        exp = load_experiment(res["experiment"])
        if exp.retrieval.mode == "none":
            continue
        model = exp.embedding.model
        retriever = Retriever(exp, build_chunks(exp, rows), embedders.setdefault(model, Embedder(model)))
        # calculator results are part of what the model saw, so they count as context too
        items = [{"id": p["id"], "question": questions[p["id"]].question, "answer": p["answer"],
                  "contexts": [c.text for c in retriever.search(questions[p["id"]].question)]
                  + [render(c) for c in p.get("calls", [])]}
                 for p in res["per_question"] if not p["abstain"] and p["answer"]]
        scores = asyncio.run(score_all(make_metric(exp.llm.judge_model), items))
        valid = [s for s in scores if not math.isnan(s)]
        out.append({"experiment": exp.name, "n_scored": len(valid), "n_failed": len(scores) - len(valid),
                    "faithfulness": round(mean(valid), 3) if valid else None,
                    "per_question": [{"id": it["id"], "faithfulness": s} for it, s in zip(items, scores)]})
        print(f"{exp.name}: faithfulness {out[-1]['faithfulness']} over {len(valid)} answers")
    (RESULTS / f"ragas_{split}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    lines = [f"RAGAS faithfulness on {split} (answered questions only, judge {gen[0]['config']['llm']['judge_model']})",
             "", "| experiment | faithfulness | scored | failed |", "|---|---|---|---|"]
    lines += [f"| {r['experiment']} | {r['faithfulness']} | {r['n_scored']} | {r['n_failed']} |" for r in out]
    (RESULTS / f"ragas_{split}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dev")
