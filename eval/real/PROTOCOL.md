# Real-user questions: selection protocol

Written and committed **before** any question was read. Purpose: a test set that neither the author nor
Claude wrote, picked by fixed rules so it cannot be cherry-picked toward what the system answers well.

## Sources and order

1. [Ortax forum](https://forum.ortax.org/), topic **PPh Orang Pribadi**, in the forum's default order on
   the day of reading (2026-12-03), read top to bottom. Pinned threads are skipped.
2. If fewer than 40 questions qualify, the topic **PPh Pasal 21** in the same way.

The first version of this protocol named Reddit r/finansial. Reddit turned out to be blocked in the browser
used for collection, so the source was changed to Ortax before any question from either site was read.
Only the forum's topic names were seen when choosing.

Posts are taken in listing order. A post is never skipped for being hard, long or out of the corpus.

## Include a post when

- it asks a question about Indonesian tax that an individual, freelancer or small business owner has
  (income tax, NPWP, SPT, bookkeeping, penalties, PPh final, withholding, and also taxes outside the
  corpus such as PPN or regional taxes), and
- the question can in principle be answered from regulation.

## Exclude a post when (reason is logged)

- `not-question`: no question, or only a story or opinion
- `not-tax`: not about tax
- `app`: about a website or app (DJP Online, Coretax) not working, or how to click through it
- `advice`: asks for a recommendation (which consultant, which bank, "worth it?") rather than a rule
- `facts`: the answer depends on facts the post does not give and a reasonable reader could not assume
- `duplicate`: same question as one already included

## Turning a post into a question

- One question per post: the main one, or the first explicit one if there are several.
- Paraphrased minimally in the poster's style. Names, employers, places and other identifying details are
  removed; amounts are kept.
- `gold_answer` is written **only from the text of the 109-pasal corpus**, not from replies in the thread
  or general knowledge.
- Type: `unanswerable` if the corpus does not answer the core of the question; otherwise `factual`,
  `calculation` or `multi-pasal` by the usual rules. If the corpus answers only part of it and the answered
  part is the core, the question is trimmed to that part and the trim is logged.
- Gold citations must be verified pasal. If the answer needs an unverified pasal, the post is logged as
  `unverified` and not used.

## Stop

At 40 included questions, or when both sources are exhausted. The natural share of unanswerable questions
is kept as found and reported.

## Labels

`source: "real"`, `split: "test"`, ids `r001`... Every question and gold answer is reviewed by the author
before it enters `eval/questions.jsonl`. The log of every post read, included or excluded with its reason,
is in `eval/real/log.md`.
