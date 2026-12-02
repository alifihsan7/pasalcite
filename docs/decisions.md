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
