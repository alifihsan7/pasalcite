"""M4: end-to-end eval per experiment: answer accuracy, citation precision/recall, abstention.

    python -m pasalcite.gen_eval [dev|test] [experiment ...]

- citation P/R/F1 at pasal level (primary) and ayat recall where the gold names an ayat (secondary)
- invalid_cite: cited pasal_id that does not exist in the corpus (made up)
- abstain_acc: share of unanswerable questions the system declined; false_abstain: answerable ones it declined
- answer_acc: an LLM judge compares the answer with gold_answer (facts and final numbers must match)
"""

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from statistics import mean

from pasalcite.config import list_experiments, load_experiment
from pasalcite.evalset import load_questions
from pasalcite.generate import answer
from pasalcite.llm import chat
from pasalcite.retrieval import Embedder, Retriever, build_chunks, load_pasal
from pasalcite.retrieval_eval import RESULTS

JUDGE = """Kamu penilai jawaban pajak. Nilai JAWABAN untuk PERTANYAAN memakai JAWABAN ACUAN dan PASAL ACUAN.
correct = true kalau kesimpulan inti dan angka akhir JAWABAN sama dengan ACUAN.
- Istilah berbeda yang maknanya setara menurut PASAL ACUAN tetap benar.
- Informasi tambahan tidak membuat salah, selama sesuai dengan PASAL ACUAN.
- Salah kalau kesimpulan atau angka akhirnya berbeda, bertentangan dengan PASAL ACUAN, atau jawaban tidak
  memberi kesimpulan yang ditanyakan.
Balas HANYA JSON: {"correct": true/false, "reason": "..."}"""


def judge(q, ans: str, model: str, pasal_text: dict[str, str]) -> bool:
    refs = "\n\n".join(f"[{p}]\n{pasal_text[p]}" for p in dict.fromkeys(c.pasal_id for c in q.gold_citations))
    user = f"PERTANYAAN: {q.question}\nJAWABAN ACUAN: {q.gold_answer}\nPASAL ACUAN:\n{refs}\n\nJAWABAN: {ans}"
    raw = chat([{"role": "system", "content": JUDGE}, {"role": "user", "content": user}], model)
    try:
        return bool(json.loads(raw[raw.find("{"):raw.rfind("}") + 1])["correct"])
    except (ValueError, KeyError):
        return False


def score(q, out: dict, corpus_ids: set[str]) -> dict:
    cited = {c["pasal_id"] for c in out["citations"]}
    s = {"abstain": out["abstain"], "invalid_cite": float(bool(cited - corpus_ids)),
         "parse_error": out["parse_error"]}
    if q.type == "unanswerable":
        s["abstain_ok"] = float(out["abstain"])
        return s
    gold = {c.pasal_id for c in q.gold_citations}
    hit = cited & gold
    p = len(hit) / len(cited) if cited else 0.0
    r = len(hit) / len(gold)
    s.update(cite_p=p, cite_r=r, cite_f1=2 * p * r / (p + r) if p + r else 0.0, false_abstain=float(out["abstain"]))
    gold_ayat = {(c.pasal_id, c.ayat) for c in q.gold_citations if c.ayat}
    if gold_ayat:
        s["ayat_r"] = len(gold_ayat & {(c["pasal_id"], c["ayat"]) for c in out["citations"]}) / len(gold_ayat)
    return s


def run(name: str, questions, rows, embedders: dict, workers: int = 4) -> dict:
    exp = load_experiment(name)
    contexts = {q.id: None for q in questions}
    if exp.retrieval.mode != "none":
        model = exp.embedding.model
        retriever = Retriever(exp, build_chunks(exp, rows), embedders.setdefault(model, Embedder(model)))
        contexts = {q.id: retriever.search(q.question) for q in questions}  # sequential; only LLM calls run in parallel
    corpus_ids = {r["pasal_id"] for r in rows}
    pasal_text = {r["pasal_id"]: r["text"] for r in rows}

    def one(q):
        out = answer(q.question, exp, contexts[q.id])
        s = score(q, out, corpus_ids)
        if q.type != "unanswerable":
            s["correct"] = float(not out["abstain"] and judge(q, out["answer"], exp.llm.judge_model, pasal_text))
        return {"id": q.id, "type": q.type, **out, **s}

    with ThreadPoolExecutor(workers) as pool:
        per_q = list(pool.map(one, questions))
    ans = [r for r in per_q if r["type"] != "unanswerable"]
    una = [r for r in per_q if r["type"] == "unanswerable"]
    m = {
        "answer_acc": mean(r["correct"] for r in ans),
        "cite_p": mean(r["cite_p"] for r in ans),
        "cite_r": mean(r["cite_r"] for r in ans),
        "cite_f1": mean(r["cite_f1"] for r in ans),
        "ayat_r": mean(r["ayat_r"] for r in ans if "ayat_r" in r) if any("ayat_r" in r for r in ans) else 0.0,
        "false_abstain": mean(r["false_abstain"] for r in ans),
        "abstain_acc": mean(r["abstain_ok"] for r in una) if una else 0.0,
        "invalid_cite": mean(r["invalid_cite"] for r in per_q),
        "parse_error": mean(float(r["parse_error"]) for r in per_q),
    }
    return {"experiment": name, "n_answerable": len(ans), "n_unanswerable": len(una),
            "metrics": {k: round(v, 3) for k, v in m.items()}, "config": exp.model_dump(), "per_question": per_q}


def table(results: list[dict]) -> str:
    cols = ["answer_acc", "cite_p", "cite_r", "cite_f1", "ayat_r", "abstain_acc", "false_abstain", "invalid_cite"]
    lines = ["| experiment | " + " | ".join(cols) + " |", "|---" * (len(cols) + 1) + "|"]
    for r in results:
        lines.append(f"| {r['experiment']} | " + " | ".join(f"{r['metrics'][c]:g}" for c in cols) + " |")
    return "\n".join(lines)


def main(split: str, names: list[str]) -> None:
    questions, errors = load_questions()
    if errors:
        sys.exit("\n".join(errors))
    questions = [q for q in questions if q.split == split]
    rows, embedders = load_pasal(), {}
    results = [run(n, questions, rows, embedders) for n in (names or list_experiments())]
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / f"generation_{split}.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    r0 = results[0]
    md = (f"Generation on {split} ({r0['n_answerable']} answerable, {r0['n_unanswerable']} unanswerable), "
          f"LLM {r0['config']['llm']['model']}\n\n{table(results)}\n")
    (RESULTS / f"generation_{split}.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    args = sys.argv[1:]
    split = args.pop(0) if args and args[0] in ("dev", "test") else "dev"
    main(split, args)
