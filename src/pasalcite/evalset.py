"""M2: eval set format, validation and the dev/test split.

One file, eval/questions.jsonl, one question per line. The user writes the questions; this module only
checks them and assigns `split` to questions that don't have one yet. A split, once set, is never changed,
so adding questions later cannot move a test question into dev.
"""

import csv
import random
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, ValidationError

from pasalcite.data import ROOT, VERIFY_CSV

QUESTIONS = ROOT / "eval" / "questions.jsonl"
DEV_SIZE = 20  # ~20 dev questions for tuning, the rest is test
SPLIT_SEED = 13

QType = Literal["factual", "multi-pasal", "calculation", "unanswerable"]


class Citation(BaseModel):
    model_config = ConfigDict(extra="forbid")
    pasal_id: str  # as in data/verification/pasal.csv, e.g. "PP-55-2022:56"
    ayat: str | None = None  # "2", "2a"; optional, only used by the secondary ayat-level metric


class Question(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: str
    question: str
    gold_answer: str
    gold_citations: list[Citation]
    type: QType
    # who wrote the first draft ("real": a public forum question, see eval/real/PROTOCOL.md); all reviewed by the user
    source: Literal["user", "claude", "real"]
    split: Literal["dev", "test"] | None = None


def load_questions(path: Path = QUESTIONS) -> tuple[list[Question], list[str]]:
    """Parse every line; a broken line becomes an error message instead of stopping the whole check."""
    questions, errors = [], []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            questions.append(Question.model_validate_json(line))
        except ValidationError as e:
            errors.append(f"line {n}: {e.errors()[0]['loc']} {e.errors()[0]['msg']}")
    return questions, errors


def load_corpus(path: Path = VERIFY_CSV) -> dict[str, dict]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return {r["pasal_id"]: r for r in csv.DictReader(f)}


# Content-word overlap (Jaccard) at which a new question probably paraphrases a dev one. Calibrated on the
# first 39 questions: dev/test pairs max 0.33, paraphrases of a dev question 0.69-1.0.
SIMILAR = 0.5
STOPWORDS = set("gw gue saya aku lo kamu yang dan di ke dari untuk buat atau itu ini ya sih nih kalau kalo apa "
                "berapa bisa nggak ga gak tidak harus sudah udah sama dengan pakai pake kena jadi ada mau juga "
                "sekarang saat apakah gimana bagaimana".split())


def content_words(text: str) -> set[str]:
    return {t for t in re.findall(r"\w+", text.lower()) if t not in STOPWORDS and len(t) > 1}


def similarity(a: str, b: str) -> float:
    wa, wb = content_words(a), content_words(b)
    return len(wa & wb) / len(wa | wb) if wa | wb else 0.0


def validate(questions: list[Question], corpus: dict[str, dict]) -> tuple[list[str], list[str]]:
    """Returns (errors, warnings). Errors break the rules of the eval set; warnings need a human look."""
    errors, warnings = [], []
    for qid, n in Counter(q.id for q in questions).items():
        if n > 1:
            errors.append(f"{qid}: id used {n} times")
    for qid, n in Counter(q.question.strip().lower() for q in questions).items():
        if n > 1:
            errors.append(f"duplicate question text: {qid[:60]!r}")

    for q in questions:
        cited = {c.pasal_id for c in q.gold_citations}
        if q.type == "unanswerable" and cited:
            errors.append(f"{q.id}: unanswerable must have no gold_citations")
        if q.type != "unanswerable" and not cited:
            errors.append(f"{q.id}: {q.type} needs at least one gold citation")
        if q.type == "multi-pasal" and len(cited) < 2:
            errors.append(f"{q.id}: multi-pasal needs at least 2 different pasal, has {len(cited)}")
        for c in q.gold_citations:
            row = corpus.get(c.pasal_id)
            if row is None:
                errors.append(f"{q.id}: {c.pasal_id} is not in the corpus")
            elif row["verified"].strip().lower() != "true":
                errors.append(f"{q.id}: {c.pasal_id} is not verified yet")
            elif c.ayat and f"({c.ayat})" not in row["text"]:
                # OCR can drop ayat markers, so this is only a hint
                warnings.append(f"{q.id}: ayat ({c.ayat}) not found in the text of {c.pasal_id}")

    # dev questions were looked at while building the system; a test question close to one is not unseen
    dev = [q for q in questions if q.split == "dev"]
    for q in questions:
        if q.split == "dev":
            continue
        score, near = max(((similarity(q.question, d.question), d.id) for d in dev), default=(0.0, None))
        if score >= SIMILAR:
            warnings.append(f"{q.id}: close to dev question {near} (overlap {score:.2f}); rewrite or drop it")
    return errors, warnings


def assign_splits(questions: list[Question], dev_size: int = DEV_SIZE, seed: int = SPLIT_SEED) -> int:
    """Give new questions a split, stratified by type so dev mirrors test. Existing splits stay put.
    Returns how many questions got a split."""
    total = len(questions)
    new = [q for q in questions if q.split is None]
    rng = random.Random(seed)
    for qtype in sorted({q.type for q in new}):
        of_type = [q for q in questions if q.type == qtype]
        target_dev = round(len(of_type) * dev_size / max(total, dev_size))
        have_dev = sum(q.split == "dev" for q in of_type)
        pool = sorted((q for q in new if q.type == qtype), key=lambda q: q.id)
        rng.shuffle(pool)
        need = max(0, target_dev - have_dev)
        for i, q in enumerate(pool):
            q.split = "dev" if i < need else "test"
    return len(new)


def save_questions(questions: list[Question], path: Path = QUESTIONS) -> None:
    lines = (q.model_dump_json(exclude_none=False) for q in questions)
    path.write_text("".join(f"{line}\n" for line in lines), encoding="utf-8")


def report(questions: list[Question]) -> str:
    by = Counter((q.type, q.split) for q in questions)
    types = ["factual", "multi-pasal", "calculation", "unanswerable"]
    rows = [f"{'type':13} {'dev':>4} {'test':>5} {'none':>5} {'total':>6}"]
    for t in types:
        d, te, no = by[(t, "dev")], by[(t, "test")], by[(t, None)]
        rows.append(f"{t:13} {d:>4} {te:>5} {no:>5} {d + te + no:>6}")
    n = len(questions)
    unans = sum(q.type == "unanswerable" for q in questions)
    rows.append(f"total {n}, unanswerable {unans / n:.0%} (target ~15%)" if n else "no questions yet")
    rows.append(f"source: {dict(Counter(q.source for q in questions))}")
    return "\n".join(rows)


def main(cmd: str) -> int:
    questions, parse_errors = load_questions()
    if cmd == "split" and not parse_errors:
        n = assign_splits(questions)
        save_questions(questions)
        print(f"assigned a split to {n} new question(s)")
    errors, warnings = validate(questions, load_corpus())
    print(report(questions))
    for w in warnings:
        print(f"WARN  {w}")
    for e in parse_errors + errors:
        print(f"ERROR {e}")
    return 1 if parse_errors or errors else 0


if __name__ == "__main__":
    if sys.argv[1:] not in (["check"], ["split"]):
        sys.exit("usage: python -m pasalcite.evalset [check|split]")
    sys.exit(main(sys.argv[1]))
