Generation on dev (17 answerable, 3 unanswerable), LLM cx/gpt-6.1-sol

| experiment | answer_acc | cite_p | cite_r | cite_f1 | ayat_r | abstain_acc | false_abstain | invalid_cite |
|---|---|---|---|---|---|---|---|---|
| no_retrieval | 0.647 | 0.52 | 0.559 | 0.529 | 0.438 | 1 | 0.353 | 0.05 |
| fixed_dense | 0.647 | 0.618 | 0.588 | 0.598 | 0.438 | 1 | 0.294 | 0 |
| pasal_dense | 0.765 | 0.706 | 0.765 | 0.716 | 0.703 | 1 | 0.059 | 0 |
| pasal_breadcrumb | 0.882 | 0.696 | 0.912 | 0.759 | 0.797 | 1 | 0.059 | 0 |
| pasal_hybrid | 0.765 | 0.559 | 0.765 | 0.625 | 0.531 | 1 | 0.235 | 0 |
| pasal_calc | 0.941 | 0.775 | 0.912 | 0.81 | 0.797 | 1 | 0.059 | 0 |
