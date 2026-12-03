"""Split the saved results of a split by question source (real forum questions vs Claude-drafted ones).

Reads results/{retrieval,generation,ragas}_<split>.json, calls nothing, writes results/by_source_<split>.md.
"""

import json
import sys
from statistics import mean

from pasalcite.evalset import load_questions
from pasalcite.gen_eval import RESULTS


def avg(rows, key):
    vals = [r[key] for r in rows if key in r and r[key] is not None]
    return f"{mean(vals):.3f}" if vals else "-"


def section(source, src_of, ret, gen, rag) -> str:
    ids = {i for i, s in src_of.items() if s == source}
    lines = [f"## {source}", "",
             "| experiment | n ans/unans | recall@5 | answer_acc | cite_f1 | abstain_acc | false_abstain | invalid_cite | faithfulness |",
             "|---" * 9 + "|"]
    ret_by = {r["experiment"]: r for r in ret}
    rag_by = {r["experiment"]: r for r in rag}
    for g in gen:
        pq = [r for r in g["per_question"] if r["id"] in ids]
        ans = [r for r in pq if r["type"] != "unanswerable"]
        una = [r for r in pq if r["type"] == "unanswerable"]
        rq = [r for r in ret_by.get(g["experiment"], {}).get("per_question", []) if r["id"] in ids]
        fq = [r for r in rag_by.get(g["experiment"], {}).get("per_question", []) if r["id"] in ids]
        lines.append(f"| {g['experiment']} | {len(ans)}/{len(una)} | {avg(rq, 'recall@5')} | {avg(ans, 'correct')} | "
                     f"{avg(ans, 'cite_f1')} | {avg(una, 'abstain_ok')} | {avg(ans, 'false_abstain')} | "
                     f"{avg(pq, 'invalid_cite')} | {avg(fq, 'faithfulness')} |")
    return "\n".join(lines)


def main(split: str) -> None:
    questions, _ = load_questions()
    src_of = {q.id: q.source for q in questions if q.split == split}
    ret, gen, rag = (json.loads((RESULTS / f"{k}_{split}.json").read_text(encoding="utf-8"))
                     for k in ("retrieval", "generation", "ragas"))
    parts = [f"Results on {split} by question source (same runs as the other {split} tables)", ""]
    parts += [section(s, src_of, ret, gen, rag) + "\n" for s in sorted(set(src_of.values()))]
    md = "\n".join(parts)
    (RESULTS / f"by_source_{split}.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "test")
