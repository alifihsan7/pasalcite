# PasalCite

Structure-aware hybrid RAG for Indonesian tax QA (freelancers and UMKM) that cites the exact pasal behind every answer.

Work in progress. Full write-up, results table and related work land at the end of the project.

## Quickstart

```bash
cp .env.example .env   # fill in LLM_BASE_URL and LLM_API_KEY
make install           # uv sync
make test
make up                # qdrant + api, then open http://localhost:8000
make health
```

`make up` needs the bge-m3 weights in `models/bge-m3/` (mounted into the container, ~2 GB):
`hf download BAAI/bge-m3 --local-dir models/bge-m3`. The API indexes the corpus at startup (~20 s in
Docker), then answers with the `pasal_calc` configuration (`PASALCITE_EXPERIMENT` to change it).

```bash
curl -X POST localhost:8000/ask -H 'Content-Type: application/json' \
  -d '{"question": "Omzet gw Rp900 juta setahun, orang pribadi. PPh finalnya berapa?"}'
```

The reply has the answer, each cited pasal with the cited ayat and the full text, any calculator steps,
and `abstain: true` when the corpus does not cover the question.

All experiment parameters live in [config.yaml](config.yaml).

## Corpus

Text comes from official PDFs on [JDIH BPK](https://peraturan.bpk.go.id), not from the
[ID_REG_Parsed](https://huggingface.co/datasets/Azzindani/ID_REG_Parsed) dataset: its article labels do not
line up with the article text, which breaks per-pasal chunking. The dataset is still used to find regulations.

| Regulation | Notes |
|---|---|
| PP 55/2022 | consolidated with PP 20/2026 (Pasal 20A inserted, 56-58 replaced, 59 deleted) |
| PP 20/2026 Pasal II | transitional rule, kept as its own unit |
| PMK 168/2023 | batang tubuh only, lampiran (TER tables) not included |
| UU PPh Pasal 4, 7, 14, 17, 21, 25 | latest amended text (UU 36/2008, UU 7/2021) |
| UU KUP Pasal 2, 3, 7, 9, 28 | latest amended text (UU 28/2007, UU 7/2021, Perppu 2/2022) |

PDFs go in `data/raw/official/` (not committed), then `make corpus` writes
[data/verification/pasal.csv](data/verification/pasal.csv).

### Verification

Every pasal is checked by hand against the official source. In the CSV:

- fix `text` (OCR errors such as `Rp5a.000.000`) and fill `bab` where it is empty, then set `verified` to `true`
- rows with `verified=true` are frozen: rerunning `make corpus` never overwrites them
- unverified rows are regenerated on each run, but their `notes` are kept
- notes starting with `PARSER:` flag a pasal heading the OCR lost; split that text by hand

Only `verified=true` pasal can be used as gold citations in the eval set.

OCR corrections for the most-cited pasal were proposed by Claude after reading the official scans
([REVIEW.md](data/verification/REVIEW.md), texts in `proposed.jsonl`) and reviewed by the author before
being marked verified.

## Eval set

[eval/questions.jsonl](eval/questions.jsonl), one question per line:

```json
{"id": "q001", "question": "...", "gold_answer": "...", "gold_citations": [{"pasal_id": "PP-55-2022:56", "ayat": "2"}], "type": "factual", "source": "user", "split": null}
```

- `type`: `factual`, `multi-pasal` (2+ different pasal), `calculation`, `unanswerable` (~15%, answer not in the corpus, no citations)
- `source`: who wrote the first draft (`user` or `claude`), or `real` for questions taken from a public tax forum
  by a fixed protocol ([eval/real/PROTOCOL.md](eval/real/PROTOCOL.md), all test); every question is reviewed by hand
- `ayat` is optional. Citation metrics are reported per pasal (primary) and per ayat where the gold has one (secondary)
- [eval/drafts/claude.jsonl](eval/drafts/claude.jsonl) holds candidates drafted by Claude from verified pasal only;
  approved ones are moved into `questions.jsonl` by hand
- [eval/GUIDE.md](eval/GUIDE.md) is the guide for writing test questions (in Indonesian); `make eval-check`
  warns when a new question is close to a dev question
- `make eval-split` assigns `split` to new questions (about 20 dev, stratified by type) and never moves an existing one;
  `make eval-check` validates without writing
