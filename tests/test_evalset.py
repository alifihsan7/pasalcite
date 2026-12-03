from collections import Counter

from pasalcite.evalset import Question, assign_splits, load_questions, save_questions, validate

CORPUS = {
    "A:1": {"verified": "true", "text": "(1) satu.\n(2) dua."},
    "A:2": {"verified": "true", "text": "teks"},
    "B:1": {"verified": "false", "text": "teks"},
}


def q(id, type="factual", cites=(("A:1", None),), **kw):
    return Question(
        id=id, question=f"soal {id}?", gold_answer="jawab", type=type, source="user",
        gold_citations=[{"pasal_id": p, "ayat": a} for p, a in cites], **kw,
    )


def test_valid_questions_pass():
    qs = [q("1"), q("2", "multi-pasal", (("A:1", "2"), ("A:2", None))), q("3", "unanswerable", ())]
    assert validate(qs, CORPUS) == ([], [])


def test_rules_are_enforced():
    qs = [
        q("1"), q("1"),  # duplicate id (and duplicate text)
        q("u", "unanswerable"),  # unanswerable with a citation
        q("f", cites=()),  # factual without a citation
        q("m", "multi-pasal", (("A:1", "1"), ("A:1", "2"))),  # two ayat of one pasal is not multi-pasal
        q("x", cites=(("Z:9", None),)),  # not in corpus
        q("v", cites=(("B:1", None),)),  # not verified
    ]
    errors, _ = validate(qs, CORPUS)
    text = "\n".join(errors)
    for expected in ["id used 2 times", "duplicate question text", "u: unanswerable must have no",
                     "f: factual needs", "m: multi-pasal needs at least 2", "Z:9 is not in the corpus",
                     "B:1 is not verified"]:
        assert expected in text


def test_real_source_is_accepted():
    assert Question.model_validate(q("r1").model_dump() | {"source": "real"}).source == "real"


def test_missing_ayat_is_only_a_warning():
    errors, warnings = validate([q("1", cites=(("A:1", "5"),))], CORPUS)
    assert errors == [] and "ayat (5)" in warnings[0]


def test_new_question_close_to_a_dev_question_is_flagged():
    dev = q("d1", split="dev").model_copy(update={"question": "Tarif PPh final untuk UMKM sekarang berapa persen?"})
    close = q("n1").model_copy(update={"question": "Berapa persen tarif PPh final buat UMKM ya?"})
    other = q("n2").model_copy(update={"question": "PTKP setahun kalau gw lajang berapa?"})
    errors, warnings = validate([dev, close, other], CORPUS)
    assert errors == [] and len(warnings) == 1 and "n1: close to dev question d1" in warnings[0]


def test_split_is_stratified_and_never_moves_existing_questions():
    qs = [q(f"f{i}") for i in range(60)] + [q(f"c{i}", "calculation") for i in range(25)]
    qs += [q(f"u{i}", "unanswerable", ()) for i in range(15)]
    assert assign_splits(qs, dev_size=20) == 100
    dev = Counter(x.type for x in qs if x.split == "dev")
    assert dev == {"factual": 12, "calculation": 5, "unanswerable": 3}

    before = {x.id: x.split for x in qs}
    qs += [q(f"n{i}") for i in range(10)]  # questions added later
    assert assign_splits(qs, dev_size=20) == 10
    assert all(x.split == before[x.id] for x in qs if x.id in before)


def test_split_is_deterministic():
    a = [q(f"f{i}") for i in range(30)]
    b = [q(f"f{i}") for i in range(30)]
    assign_splits(a, dev_size=6)
    assign_splits(b, dev_size=6)
    assert [x.split for x in a] == [x.split for x in b]


def test_roundtrip_and_parse_errors(tmp_path):
    path = tmp_path / "q.jsonl"
    save_questions([q("1", split="dev")], path)
    path.write_text(path.read_text(encoding="utf-8") + '{"id": "2", "type": "opinion"}\n', encoding="utf-8")
    questions, errors = load_questions(path)
    assert [x.id for x in questions] == ["1"] and questions[0].split == "dev"
    assert len(errors) == 1 and errors[0].startswith("line 2")
