# Design decisions

Options considered for each core choice, what was picked and why. Numbers come from `results/`.

## Corpus (M1)

- **Source**: official BPK PDFs, not the HF dataset (its article labels do not line up with the text).
- **Amendments**: one consolidated, in-force text per pasal (PP 55/2022 + PP 20/2026; UU PPh and UU KUP pasal
  taken from the latest amending law). No original-and-amendment pairs, so retrieval never has to pick between
  two versions of the same pasal.
- **Indexing scope**: all 109 pasal are indexed; only verified pasal can be gold citations.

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
