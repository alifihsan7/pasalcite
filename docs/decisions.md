# Design decisions

Options considered for each core choice, what was picked and why. Numbers come from `results/`.

## Corpus (M1)

- **Source**: official BPK PDFs, not the HF dataset (its article labels do not line up with the text).
- **Amendments**: one consolidated, in-force text per pasal (PP 55/2022 + PP 20/2026; UU PPh and UU KUP pasal
  taken from the latest amending law). No original-and-amendment pairs, so retrieval never has to pick between
  two versions of the same pasal.
- **Indexing scope**: all 110 pasal are indexed; only verified pasal can be gold citations. All experiments ran
  on 109: PP 55 Pasal 27 was merged into Pasal 26 until after the test run (see Test results).

## Eval set (M2)

- Citation metrics at pasal level (primary) and ayat level where the gold names one (secondary).
- Unanswerable = closed world: the answer is not in the 109-pasal corpus.
- One file with a `split` field; dev ~20 questions stratified by type, split never moves.
- The first 39 questions were drafted by Claude from verified pasal (`source: "claude"`), so dev is
  currently Claude-written. Questions written by the author go mostly to test.

## Chunking (M3)

| option | for | against |
|---|---|---|
| **fixed** 200 words, 40 overlap | model-agnostic baseline, the usual default | cuts through pasal and ayat; a chunk can mix 2-3 pasal |
| **pasal** (one chunk per pasal) | unit of citation = unit of retrieval | uneven length: median 160 words, max 1,907 (UU PPh Pasal 4) |
| pasal split by ayat | even lengths | ayat without their pasal lose context; not needed with an 8k-token model |

- Fixed size 200 words is near the median pasal length (160), so the comparison is about *where* the cut
  is, not chunk size. Overlap 20% is the common default.
- Size is counted in words, not model tokens, so it does not change when the embedding model changes.
- Fixed chunks are cut per regulation and keep the "Pasal N" heading in the text, as in the source.
- **Breadcrumb**: `regulation tentang title > BAB > Pasal N` prepended to the pasal text. Pasal text alone
  often does not say which law it belongs to ("Tarif ... sebesar 0,5%"); the header puts that back. It is
  its own experiment so its effect is measured, not assumed.

## Embedding (M3)

| option | for | against |
|---|---|---|
| **BAAI/bge-m3** | multilingual, strong on Indonesian, 8,192-token input | 568M params, slower on CPU |
| intfloat/multilingual-e5-large | strong, common baseline | 512-token limit truncates the long pasal (p90 is 421 words), which would bias the fixed vs pasal comparison |
| embedding API via 9router | no local compute | costs money, results depend on a remote model that can change |

Picked bge-m3: the corpus is small (~25k words), so CPU speed does not matter, and the long input means
the longest pasal are embedded in full. Vectors are cached on disk by text hash (`data/cache/`).

## Retrieval (M3)

- **Vector store**: Qdrant (cosine). In-process for experiments, the compose service for the API.
- **BM25**: `rank_bm25` (Okapi), lowercase word tokens, no stemming or stopwords. Legal questions often
  contain exact terms ("PTKP", "Pasal 21", "peredaran bruto") that dense models can blur; BM25 keeps them.
- **Fusion**: Reciprocal Rank Fusion with k=60 over the full dense and BM25 rankings. RRF uses ranks only,
  so the two score scales never need to be calibrated, and k=60 is the value from the original paper
  rather than a number tuned on a 20-question dev set.
- **top_k = 5** chunks go to the LLM.

## Retrieval metrics (M3)

- k counts chunks, not pasal, so every strategy hands the LLM the same number of chunks.
- A gold pasal is retrieved at k if any of the top-k chunks contains part of it. This is lenient to fixed
  chunks (a chunk with only a few words of the gold pasal still counts); `words@5` reports the context cost.
- hit@k, recall@k (share of gold pasal found), MRR@10. Unanswerable questions are scored in M4.

## Retrieval results on dev (M3)

From `results/retrieval_dev.md`, 17 answerable dev questions (all Claude-drafted). One question moves a
hit/recall number by ~0.06, so only differences of 2+ questions are worth reading; nothing was tuned on
these numbers.

- **Pasal is at least as good as fixed** on every metric (recall@10 0.94 vs 0.85, hit@5 0.88 vs 0.82, ties
  on hit@1), at ~1.7x the context words. Each gap is 1-2 questions, so this is a direction, not a result yet.
- **Breadcrumb** raises recall@5 (0.76 -> 0.85): questions that need UU PPh Pasal 7 next to PP 55 find it
  once the chunk names its law. It lowers hit@1 (0.53 -> 0.41): UU PPh Pasal 17 and PP 55 transitional pasal
  now share "Pajak Penghasilan" headers and push the gold pasal to rank 2-3.
- **Hybrid** gives the best recall@10 (0.97), and is the only one that finds UU PPh Pasal 7 ayat (2a) for
  "omzet Rp400 juta" in the top 5.
- **Known miss**: UU KUP Pasal 2 ayat (4a) ("NPWP secara jabatan ... dihitung mundur") is missed by every
  pasal strategy in the top 5 but found by fixed chunks at rank 3: one embedding for a 10-ayat pasal blurs
  a single ayat. Candidate fix if more dev questions show the same pattern (test is only for the final run): split pasal longer than ~400 words by ayat, keep the
  pasal_id on every piece.

## Generation (M4)

- **LLM**: `cx/gpt-6.1-sol` through 9router (ChatGPT subscription), chosen by the author; temperature 0;
  every response cached on disk, so a rerun gives the same answers and costs nothing. The router adds its
  own ~2,500-token system prompt that we cannot see or change: a known limitation.
- **Output**: JSON `{answer, citations[{pasal_id, ayat}], abstain}`. Citations must be one of the
  `[Sumber: ...]` labels in the context, so they can be scored exactly; free-text citations would need fuzzy
  matching that hides errors.
- **Abstention**: the prompt tells the model to answer only from the context and to abstain instead of
  guessing. `no_retrieval` gets the same rules plus the list of the 5 regulations, so its unanswerable
  questions are defined the same way (closed world).
- **Answer correctness**: an LLM judge (same model) compares the answer with `gold_answer` and the text of
  the gold pasal. The first judge saw only the gold answer and marked correct answers wrong (equivalent
  terms, and in c033 an extra fact that was right per PP 20/2026 Pasal II huruf f and missing from the gold
  answer). Fixes, both made on dev: the judge now also reads the gold pasal, and c033's gold answer was
  corrected.

## Generation results on dev (M4)

`results/generation_dev.md`: 17 answerable + 3 unanswerable dev questions; same caveat on sample size.

- **Retrieval helps, but less than expected**: no_retrieval already answers 0.65 correctly (the model knows
  Indonesian tax law), but its citations are worse (F1 0.53 vs 0.73) and it made up one pasal_id.
- **pasal_breadcrumb is best** on answer accuracy (0.82) and citation recall (0.85), with 1 false abstention.
- **Wrong answers mostly come from retrieval**: when PP 55 Pasal 56 (the 0,5% rate) or UU PPh Pasal 7 ayat
  (2a) (the Rp500 juta exemption) is not in the top 5, the model either abstains or computes without the
  exemption. It does not invent the missing rule.
- **Hybrid hurts end to end** (false abstain 0.24 vs 0.06), although its recall@10 is the best: BM25 pulls
  UU PPh Pasal 17/25 ("Pajak Penghasilan" everywhere) into the top 5 and pushes Pasal 56 out. The LLM only
  sees the top 5, so recall@5 is the retrieval number that matters.
- **Abstention on unanswerable**: 3/3 in every config, too few questions to say anything yet.

## RAGAS faithfulness on dev (M4)

`results/ragas_dev.md`, RAGAS 0.4.4 `Faithfulness` with the same judge model; answered questions only.

| fixed_dense | pasal_dense | pasal_breadcrumb | pasal_hybrid |
|---|---|---|---|
| 0.86 | 0.92 | 0.94 | 0.97 |

- Pasal chunks give more faithful answers than fixed chunks: whole pasal leave less for the model to fill in.
- Hybrid scores highest because it answers fewer questions (13 vs 16): it abstains on the hard ones.
  Faithfulness has to be read next to `false_abstain`.
- The low scores are not hallucinations. They come from (1) calculations: a computed figure such as
  "0,9167% per bulan" or "Rp275.000" is not written in the context, so RAGAS marks it unsupported; and
  (2) everyday terms the regulation does not use ("CV" for persekutuan komanditer, "UMKM" for Wajib Pajak
  dengan peredaran bruto tertentu). Both lower faithfulness without a wrong fact. The calculator tool (M5)
  would move the arithmetic out of the free text.

## Calculator (M5)

| option | for | against |
|---|---|---|
| **LLM picks a calculation, code computes** | exact arithmetic; each rule tied to a verified pasal + ayat | only covers the rules that were coded |
| native tool calling | standard API | 9router's support for it is unknown; JSON mode already works |
| let the LLM do the math (M4) | nothing to build | correct on dev, but RAGAS cannot trace computed numbers to the context |

- Four calculators in `src/pasalcite/calculator.py`: PPh final 0,5% with the Rp500 juta exemption for
  individuals (PP 55 Pasal 56-57, UU PPh Pasal 7 ayat 2a), PTKP (UU PPh Pasal 7 ayat 1), Pasal 17 brackets
  with rounding and partial year (ayat 1, 4, 5), late-payment interest (UU KUP Pasal 9 ayat 2a, 2c).
  Unit tests use amounts that are not in the eval set.
- Protocol, one round: the model either answers or replies `{"calls": [...]}`; code runs the calls and sends
  back the steps and result with their legal basis; the model writes the final JSON answer. Bad names or
  arguments go back as an error message instead of crashing.
- The basis pasal may be cited even if retrieval missed them. This is honest (the rule in code comes from
  that pasal) but it means `pasal_calc` citation numbers are not a pure retrieval comparison.
- RAGAS gets the calculator output as extra context, because the model saw it.

## Calculator results on dev (M5)

`pasal_calc` = `pasal_breadcrumb` + calculator. 17 answerable dev questions, 5 of them calculations.

| | answer_acc | cite_f1 | faithfulness |
|---|---|---|---|
| pasal_breadcrumb | 0.82 | 0.73 | 0.94 |
| pasal_calc | 0.94 | 0.81 | 0.94 |

- The model called the calculator on all 5 calculation questions and on nothing else, always with the right
  arguments. Calculation accuracy 4/5 -> 5/5: c021 (omzet Rp400 juta) was wrong before and is now Rp0.
- Faithfulness on calculations goes up where M4 was low (c019 0.57 -> 1.0, c026 0.43 -> 1.0): the computed
  numbers are now in the context. This confirms the M4 reading that those low scores were not hallucinations.
- The other +1 correct answer (c032) did not use the calculator: the longer system prompt changed an answer
  that M4 got wrong. Its faithfulness also fell (1.0 -> 0.4), so the overall faithfulness is flat. Prompt
  changes move single answers; with 17 questions, only the calculation subset is a real signal here.

## Dev rerun after the corpus update

The second verification batch corrected the text of UU PPh Pasal 4 and Pasal 25, so dev was run again
before the test run (`results/*_dev.*`, 2026-12-03). The numbers in the sections above are from before.

| | recall@5 | answer_acc | cite_f1 | faithfulness |
|---|---|---|---|---|
| fixed_dense | 0.71 -> 0.72 | 0.71 -> 0.65 | 0.60 -> 0.60 | 0.86 -> 0.88 |
| pasal_dense | 0.76 -> 0.76 | 0.76 -> 0.76 | 0.70 -> 0.72 | 0.92 -> 0.93 |
| pasal_breadcrumb | 0.85 -> 0.91 | 0.82 -> 0.88 | 0.73 -> 0.76 | 0.94 -> 0.93 |
| pasal_hybrid | 0.82 -> 0.82 | 0.76 -> 0.76 | 0.64 -> 0.63 | 0.97 -> 0.97 |
| pasal_calc | 0.85 -> 0.91 | 0.94 -> 0.94 | 0.81 -> 0.81 | 0.94 -> 0.93 |

- **c021 (omzet Rp400 juta) is now right without the calculator.** With the corrected text, UU PPh Pasal 4
  drops out of the breadcrumb top 5 and Pasal 7 (the Rp500 juta exemption) comes in. So the M5 finding
  "calculator fixes c021" no longer separates the two configs. On dev, `pasal_calc` and `pasal_breadcrumb`
  now differ in correctness only on c032, the prompt effect noted in M5. What the calculator still adds on
  dev is cleaner citations (c011, c022, c029) and traceable numbers for RAGAS.
- **fixed_dense loses c015** (false abstention): the chunk with UU PPh Pasal 17 fell out of its top 5.
- **Answers change when only the order of the context changes.** Several answers were rewritten although the
  same 5 chunks were retrieved in a different order, and most still scored the same. That is the noise floor
  for a single question on this model.
- Nothing was tuned on these numbers. The test run uses this corpus and these configs as they are.

## Test results (final run, 2026-12-03)

Run once on 59 test questions: 19 drafted by Claude (16 answerable, 3 unanswerable) and 40 real forum
questions (13 answerable, 27 unanswerable). Tables: `results/{retrieval,generation,ragas}_test.md`, split by
source in `results/by_source_test.md` (`python -m pasalcite.by_source test`). Nothing was changed after
seeing these numbers.

| | answer_acc claude | answer_acc real | abstain_acc real | false_abstain real | invalid_cite real |
|---|---|---|---|---|---|
| no_retrieval | 0.88 | 0.77 | 0.52 | 0.23 | 0.48 |
| fixed_dense | 0.63 | 0.23 | 0.93 | 0.54 | 0 |
| pasal_dense | 0.94 | 0.46 | 0.93 | 0.31 | 0 |
| pasal_breadcrumb | 0.88 | 0.31 | 0.89 | 0.38 | 0 |
| pasal_hybrid | 0.88 | 0.38 | 0.96 | 0.46 | 0 |
| pasal_calc | 0.88 | 0.23 | 0.89 | 0.38 | 0 |

- **Pasal beats fixed chunks** on both sources (answer_acc 0.94 vs 0.63 and 0.46 vs 0.23), the one dev
  finding that held.
- **Breadcrumb, hybrid and the calculator did not hold up.** On Claude's test questions they tie with plain
  pasal_dense or lose 1 question; on real questions pasal_dense is best. The dev ranking (breadcrumb first)
  came from 17 questions.
- **Real questions are much harder.** They are long and colloquial, and retrieval recall@5 falls from
  0.84-0.88 to 0.45-0.59. When the gold pasal is missing the system abstains, as designed: false_abstain
  0.31-0.54 on real questions.
- **no_retrieval answers more real questions (0.77) but cannot be trusted**: it answers 48% of the real
  unanswerable questions instead of abstaining, and its invalid_cite on real questions is 0.48 (cited
  pasal_id that are not in the corpus).
  Retrieval trades coverage for answers that stay inside the corpus.
- **Gold answers on real questions are partly too narrow.** Gold could only use verified pasal. In r032 and
  r037 the system answered from unverified pasal (PP 55 Pasal 61 and Pasal 9) that are more specific than
  the gold, and the judge marked it wrong. r032's gold ("no longer final") is incomplete: PP 55 Pasal 61
  keeps the 0,5% until the end of the year the limit is passed. Real-question accuracy is a lower bound.
- **Calculator bug**: in r011 `pasal_calc` called `ptkp` and then returned an empty answer without
  abstaining. Cause: one calculator round only, and the model's second request (`pph_pasal17` on the PKP)
  was parsed as the final answer. It is scored wrong in these results. Fixed after the test run: up to 3
  rounds (`CALC_ROUNDS`), and a model still asking for the calculator after that abstains instead of
  returning nothing. Run alone after the fix, r011 answers Rp53.250.000 with two calls. The test split was
  not rerun.
- **PP 55 Pasal 27 split out after the test run.** OCR read its heading as "Pasal2T", so its text sat at
  the end of Pasal 26 in every run (dev and test), flagged with a `PARSER:` note. The parser now reads a
  trailing T after a digit as 7, and the corpus has 110 pasal. Neither pasal is gold for any question; on
  test, Pasal 26 was retrieved once (`fixed_dense`, as context) and never cited. Not rerun.
- **OCR cleanup after the test run.** New rules in `fix_ocr` correct "danlatau"/"danf atau" to dan/atau,
  O inside numbers (2O, Rp5OO.OOO.OOO,OO), "o/o" to % and "Pasal24" to Pasal 24. This changed 17 unverified
  PP 55 pasal (verified rows are frozen). Left for manual verification: "Rpa.80O..." in Pasal 61 and
  "12,54/o" in Pasal 21. Not rerun.
- **Faithfulness** is 0.90-1.00 everywhere; it only scores answered questions, so it rewards abstaining.

## API and UI (M6)

- **Config served**: `pasal_dense`, the best on test. It was `pasal_calc` (best on dev) until the test
  run; switching the served config does not change any eval number. It is an env var, so the API can serve
  any experiment.
- **`POST /ask`** returns the answer, `abstain`, calculator steps, and each citation with its ayat text, the
  full pasal and a `verified` flag (the UI marks text that was not checked by hand). A cited pasal_id that is
  not in the corpus comes back as `found: false` instead of being dropped, so a made-up citation is visible.
- **UI**: one static HTML page served by FastAPI, no frontend framework or build step. The answer is set
  with `textContent`, never as HTML, so model output cannot inject markup.
- **Startup**: the index is built before the server accepts requests (~20 s in Docker, ~2 min on the
  Windows dev machine, mostly loading bge-m3), so the first question is not slow.
- **Concurrency**: one retriever per process behind a lock; the LLM call, which takes ~10 s, is outside
  the lock. Enough for a demo; a real deployment would run several workers.
- **Docker**: bge-m3 is mounted from `models/` instead of baked into the image. Linux gets the CPU-only
  torch build (`tool.uv.sources`), which keeps ~4 GB of CUDA libraries out of the image (2.4 GB total).
- **Left out**: auth, streaming, chat history, cloud deploy (out of scope).

## Corpus v2, phase 1: UU PPh Pasal 2, 6, 8, 9 (after the v1 test run)

All results above are corpus v1 (git tag `v1.0`). v2 adds the four UU PPh pasal that real questions asked
about most and v1 lacked: Pasal 2 (subjek pajak, residency), 6 (deductible costs), 8 (family taxation),
9 (non-deductible costs). 114 pasal.

- **Latest text per pasal**, found by reading the amendment instructions in each amending law: Pasal 2 from
  Perppu 2/2022 (Cipta Kerja, set as UU 6/2023), Pasal 6 and 9 from UU 7/2021 (HPP), Pasal 8 from
  UU 36/2008. Each is a full replacement ("sehingga berbunyi"); HPP's instruction names only ayat (1) of
  Pasal 6 and 9 but its text carries every ayat. No parser change was needed.
- **Unverified.** OCR typos found so far are in the `notes` column (Pasal 2, 6, 9). They cannot be gold
  until checked by hand.
- **Retrieval on dev** (no generation run):

  | config | hit@1 v1 -> v2 | recall@5 v1 -> v2 |
  |---|---|---|
  | fixed_dense | 0.53 -> 0.53 | 0.72 -> 0.66 |
  | pasal_dense | 0.53 -> 0.53 | 0.77 -> 0.77 |
  | pasal_breadcrumb | 0.41 -> 0.47 | 0.91 -> 0.91 |
  | pasal_hybrid | 0.41 -> 0.47 | 0.82 -> 0.82 |

  Per-pasal retrieval is unhurt by the extra pasal; fixed chunks lose some recall to the new ones.
  `results/` still holds the v1 numbers.
- **Not tested.** The test split is final for v1. Several real test questions labeled unanswerable in v1
  are about v2 pasal (r001, r002, r004, r005, r014, r016, r019, r036 on family taxation and residency), so
  measuring v2 needs those labels reviewed against v2, or new questions.

## Corpus v2, phases 2-4: TER, PPN, PPh final sewa (after the v1 test run)

134 pasal from nine regulations. Sources are official BPK PDFs, downloaded with the author's approval.

- **Added**: UU PPh Pasal 23; UU PPN Pasal 3A and 4 (UU 42/2009) and 4A, 7, 9A (HPP); PMK 68/2010 Pasal 1
  and 4 as amended by PMK 197/2013 (PPN small-business limit Rp4,8 miliar, duty to register as PKP);
  PP 34/2017 (PPh final 10% on rent, 7 pasal); PP 58/2023 (TER, 5 pasal). All unverified; known OCR and
  layout problems are in the `notes` column (UU PPN 4A ayat numbering, PP 34 Pasal 3/4/7, PP 58 Pasal 5).
- **Footer**: Berita Negara PDFs (PMK 197) print "www.djpp.kemenkumham.go.id" and "2013, No.1521 2" on every
  page; `clean` drops those lines. No existing pasal changed.
- **Phase 2 (norma, PER-17/PJ/2015) skipped.** It is a Dirjen regulation, not on BPK, and every official
  pajak.go.id link (main text and lampiran) returned 404 on 2026-12-03 after the site was restructured. Only
  third-party copies were left, and the corpus only uses official sources.
- **TER tables** (`pasalcite.ter`): the lampiran digits OCR badly ("o,250/o", "RpIO.TOO.OOO,OO"), so values
  are read from the amounts and rates written in words, with OCR-tolerant matching (exact word, two joined
  words like "tigajuta", or a same-length typo like "tqjuh"). Columns come out of order on some pages, so
  bounds and rates are read as two ordered lists. The parse fails unless every row starts where the previous
  one ended, both lists strictly increase, and their counts match. Result: A 44 rows, B 40, C 41, daily 2,
  the row counts of the PP. One amount had unreadable words and was taken from its digits; continuity
  confirms it. The parser first read "seratus dua puluh lima" as 1025 and "tigajuta" as "tiga"; both were
  caught by the continuity check.
- **`pph21_ter` calculator**: category from the PTKP status as in PP 58 Pasal 2 ayat (4) (dependants capped
  at 3), bruto x rate, rounded to whole rupiah; the daily table stops at Rp2,5 juta, above which it refuses.
- **Prompt and UI** list the nine regulations. This changes the `no_retrieval` prompt for v2 runs.
- **Retrieval on dev** with 134 pasal (v1 -> v2): recall@5 `pasal_dense` 0.77 -> 0.71, `pasal_breadcrumb`
  0.91 -> 0.82, `pasal_hybrid` 0.82 -> 0.82, `fixed_dense` 0.72 -> 0.66. c014 (Rp4,8 miliar limit of the
  PPh final scheme, PP 55 Pasal 58) loses its gold to PMK 68/2010 Pasal 1 and 4, the PPN small-business limit,
  which uses the same Rp4,8 miliar figure. c029 loses PP 55 Pasal 57 to PP 58 Pasal 2. A wider corpus brings
  real near-duplicates, so v2 needs its own eval before any claim about it.
