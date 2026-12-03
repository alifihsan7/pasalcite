# PasalCite

RAG for Indonesian tax questions from freelancers and UMKM that cites the exact pasal behind every answer,
and declines when the regulations it holds do not answer the question.

![PasalCite answering "omzet Rp300 juta, kena PPh?" with Rp0 and citing UU PPh Pasal 7 ayat (2a), the cited ayat highlighted](docs/img/ui.png)

The project is an experiment: does chunking regulations by pasal beat fixed-size chunks, and do a
breadcrumb header, hybrid BM25 + dense retrieval and a calculator tool help on top of that? It was measured
on Claude-written questions and on 40 real questions taken from a public tax forum.

## Results

Final test run, once, on 59 questions (`results/*_test.md`), on corpus v1 (git tag `v1.0`, 109 pasal). The
current corpus v2 (134 pasal: more UU PPh pasal, PPN, PPh final sewa, TER) has not been tested. "Claude" questions were drafted by Claude from
the regulation text; "real" questions are taken from the [Ortax forum](https://forum.ortax.org/) by a fixed
protocol ([eval/real/PROTOCOL.md](eval/real/PROTOCOL.md)). Every question and gold answer was reviewed by
the author.

| config | answer accuracy, Claude (16) | answer accuracy, real (13) | abstains when it should, real (27) | wrongly abstains, real | invalid citations, real |
|---|---|---|---|---|---|
| no_retrieval | 0.88 | 0.77 | 0.52 | 0.23 | 0.48 |
| fixed_dense | 0.63 | 0.23 | 0.93 | 0.54 | 0 |
| **pasal_dense** | **0.94** | **0.46** | 0.93 | 0.31 | 0 |
| pasal_breadcrumb | 0.88 | 0.31 | 0.89 | 0.38 | 0 |
| pasal_hybrid | 0.88 | 0.38 | 0.96 | 0.46 | 0 |
| pasal_calc | 0.88 | 0.23 | 0.89 | 0.38 | 0 |

Numbers in brackets are question counts (answerable, or unanswerable for the abstain column). Retrieval
metrics, citation precision/recall, ayat recall and RAGAS faithfulness are in
[results/by_source_test.md](results/by_source_test.md).

What the test shows:

- **One chunk per pasal beats fixed 200-word chunks** on both question sources (0.94 vs 0.63, 0.46 vs 0.23).
  This is the only dev finding that held on test.
- **Breadcrumb headers, hybrid retrieval and the calculator did not help.** On dev (17 answerable
  questions) breadcrumb and the calculator came out ahead. On test they tie with plain pasal retrieval or
  lose, and on the real questions plain `pasal_dense` is best.
- **Real questions are much harder.** They are long and colloquial, and recall@5 of the gold pasal falls from
  0.84-0.88 to 0.45-0.59. When the right pasal is not retrieved the system declines to answer, so it
  wrongly abstains on 31-54% of answerable real questions.
- **Without retrieval the model answers more but cannot be trusted.** `no_retrieval` gets 77% of the
  answerable real questions right from what the model already knows. But it answers half of the questions
  the corpus cannot answer, and it cites pasal that are not in the corpus (invalid citations 0.48).
  With retrieval, invalid citations are 0 and 89-96% of unanswerable real questions are declined.
- **Most real questions are outside the corpus**: 27 of 40 (68%) ask about rules the five v1 regulations
  do not contain (KLU codes, SPT form fields, tax residency, family taxation under UU PPh Pasal 8; v2 adds the
  last two).

How the configs were chosen and the dev results are in [docs/decisions.md](docs/decisions.md).

## How it works

```mermaid
flowchart LR
    Q[Question] --> R["Retrieve top 5 pasal<br/>bge-m3 in Qdrant, optional BM25 + RRF"]
    R --> L["LLM answers in JSON<br/>from the retrieved pasal only"]
    L -. optional .-> C["Calculator<br/>PPh final, PTKP, Pasal 17, bunga"]
    C -.-> L
    L --> A["Answer + cited pasal and ayat"]
    L --> X["Abstain: not in the corpus"]
```

1. **Corpus**: 134 pasal from nine regulations, one row per pasal with its in-force text
   ([data/verification/pasal.csv](data/verification/pasal.csv)).
2. **Chunking** (`chunking` in [config.yaml](config.yaml)): fixed 200-word chunks with 40 words overlap, or
   one chunk per pasal, optionally with a `regulation > BAB > Pasal` header.
3. **Retrieval**: [BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3) embeddings in Qdrant, optionally fused
   with BM25 by Reciprocal Rank Fusion (k=60). The top 5 chunks go to the LLM.
4. **Generation**: the LLM answers in JSON with `citations` that must be one of the retrieved pasal labels,
   or sets `abstain: true`. With the calculator on, it can ask code to compute PPh final 0,5%, PTKP,
   Pasal 17 brackets, late-payment interest or PPh 21 with the TER rates of PP 58/2023, each tied to its pasal.
5. **Evaluation**: answer accuracy by an LLM judge that sees the gold answer and the gold pasal text,
   citation precision/recall at pasal and ayat level, abstention, and RAGAS faithfulness.

| config | chunks | breadcrumb | retrieval | calculator |
|---|---|---|---|---|
| no_retrieval | - | - | none | no |
| fixed_dense | fixed 200 words | no | dense | no |
| pasal_dense | per pasal | no | dense | no |
| pasal_breadcrumb | per pasal | yes | dense | no |
| pasal_hybrid | per pasal | yes | dense + BM25 | no |
| pasal_calc | per pasal | yes | dense | yes |

## Limitations

- **Small samples.** 29 answerable test questions (16 + 13). One question moves accuracy by 6-8 points, so
  only large gaps mean anything. Dev had 17 answerable questions, and the dev ranking did not survive test.
- **One model for answers and judging.** The same model (`cx/gpt-6.1-sol` through a ChatGPT-subscription
  router, temperature 0) writes and grades answers. The router adds a system prompt that cannot be seen or
  changed.
- **Gold answers only use verified pasal.** 18 of 134 pasal are checked by hand against the official
  source. Some real-question answers are more specific in unverified pasal: in r032 and r037 the system
  answered from PP 55 Pasal 61 and Pasal 9 and was marked wrong against a narrower gold answer. The gold for
  r032 is incomplete (Pasal 61 keeps the 0,5% rate until the end of the year the Rp4,8 miliar limit is
  passed). Accuracy on real questions is a lower bound.
- **Some test questions were seen during development.** Calculation questions c023-c027 were read while
  designing the calculator, and the partial-year parameter was added after reading c027.
- **The real-question protocol changed during collection.** Reddit was blocked, so the source was switched
  to Ortax before any question was read. While reading, two rules were added: company-side questions were
  excluded, and questions about which SPT form field to fill were treated like app questions. For two posts a
  forum reply was seen by accident. All of this is logged in [eval/real/log.md](eval/real/log.md).
- **Calculator bug in the test run.** The calculator allowed one round only. In r011 the model asked for PTKP
  and then for the Pasal 17 tax on the result, and the second request came back as an empty answer, scored
  wrong. Fixed after the test run (up to 3 rounds; r011 now gives Rp53.250.000). The test numbers above are
  from before the fix and were not rerun.
- **RAGAS faithfulness only scores answered questions**, so a config that abstains more can score higher.
  It is 0.90-1.00 on test for every config.
- **Corpus scope.** The v1 corpus had five regulations, and most real questions fell outside it. The experiments ran on 109 pasal: PP 55 Pasal 27 was merged into Pasal 26 by an OCR heading error
  and was split out after the test run. It is not gold for any question. OCR errors in 17 unverified pasal
  (dan/atau, O in numbers, o/o for %) were also fixed after the test run. Corpus v2 came after the test run
  too and is not verified or tested; see [docs/decisions.md](docs/decisions.md). Norma percentages
  (PER-17/PJ/2015) are still missing: the official copies on pajak.go.id were offline when v2 was built.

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
Docker), then answers with the `pasal_dense` configuration, the best on test (`PASALCITE_EXPERIMENT` to
change it, e.g. `pasal_calc` for the calculator).

```bash
curl -X POST localhost:8000/ask -H 'Content-Type: application/json' \
  -d '{"question": "Omzet gw Rp900 juta setahun, orang pribadi. PPh finalnya berapa?"}'
```

The reply has the answer, each cited pasal with the cited ayat and the full text, any calculator steps,
and `abstain: true` when the corpus does not cover the question.

All experiment parameters live in [config.yaml](config.yaml). To reproduce the results (LLM responses are
cached in `data/cache/`):

```bash
make eval-retrieval SPLIT=test
make eval-generation SPLIT=test
make eval-ragas SPLIT=test
uv run python -m pasalcite.by_source test
```

## Corpus

Text comes from official PDFs on [JDIH BPK](https://peraturan.bpk.go.id), not from the
[ID_REG_Parsed](https://huggingface.co/datasets/Azzindani/ID_REG_Parsed) dataset: its article labels do not
line up with the article text, which breaks per-pasal chunking. The dataset is still used to find regulations.

| Regulation | Notes |
|---|---|
| PP 55/2022 | consolidated with PP 20/2026 (Pasal 20A inserted, 56-58 replaced, 59 deleted) |
| PP 20/2026 Pasal II | transitional rule, kept as its own unit |
| PMK 168/2023 | batang tubuh only; the lampiran (forms and worked examples) is not included, and the TER rate tables are in PP 58/2023, not in the corpus |
| UU PPh Pasal 2, 4, 6, 7, 8, 9, 14, 17, 21, 23, 25 | latest amended text (UU 36/2008, UU 7/2021, Perppu 2/2022); 2, 6, 8, 9, 23 added in v2 |
| UU KUP Pasal 2, 3, 7, 9, 28 | latest amended text (UU 28/2007, UU 7/2021, Perppu 2/2022) |
| UU PPN Pasal 3A, 4, 4A, 7, 9A | v2; latest amended text (UU 42/2009, UU 7/2021) |
| PMK 68/2010 Pasal 1, 4 | v2; as amended by PMK 197/2013 (PPN small-business limit Rp4,8 miliar) |
| PP 34/2017 | v2; PPh final on renting out land and buildings |
| PP 58/2023 | v2; TER for PPh 21. The lampiran rate tables are parsed into [data/ter.json](data/ter.json) for the calculator |

PDFs go in `data/raw/official/` (not committed), then `make corpus` writes
[data/verification/pasal.csv](data/verification/pasal.csv).

### Verification

Every pasal used as a gold citation is checked by hand against the official source. In the CSV:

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

- `type`: `factual`, `multi-pasal` (2+ different pasal), `calculation`, `unanswerable` (answer not in the
  corpus, no citations)
- `source`: who wrote the first draft (`user` or `claude`), or `real` for questions taken from a public tax forum
  by a fixed protocol ([eval/real/PROTOCOL.md](eval/real/PROTOCOL.md), all test); every question is reviewed by hand
- `ayat` is optional. Citation metrics are reported per pasal (primary) and per ayat where the gold has one (secondary)
- [eval/drafts/claude.jsonl](eval/drafts/claude.jsonl) holds candidates drafted by Claude from verified pasal only;
  approved ones are moved into `questions.jsonl` by hand
- [eval/GUIDE.md](eval/GUIDE.md) is the guide for writing test questions (in Indonesian); `make eval-check`
  warns when a new question is close to a dev question
- `make eval-split` assigns `split` to new questions (about 20 dev, stratified by type) and never moves an existing one;
  `make eval-check` validates without writing

Current set: 79 questions, 20 dev and 59 test. Dev is all Claude-written; test is 19 Claude-written and 40 real.

## Related work

- Reciprocal Rank Fusion: Cormack, Clarke and Buettcher, SIGIR 2009.
- BM25: Robertson and Zaragoza, "The Probabilistic Relevance Framework: BM25 and Beyond", 2009.
- BGE-M3: Chen et al., "BGE M3-Embedding", 2024.
- RAGAS: Es et al., "RAGAS: Automated Evaluation of Retrieval Augmented Generation", 2023.
