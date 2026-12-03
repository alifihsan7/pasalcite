Generation on test (29 answerable, 30 unanswerable), LLM cx/gpt-6.1-sol

| experiment | answer_acc | cite_p | cite_r | cite_f1 | ayat_r | abstain_acc | false_abstain | invalid_cite |
|---|---|---|---|---|---|---|---|---|
| no_retrieval | 0.828 | 0.641 | 0.799 | 0.679 | 0.744 | 0.567 | 0.138 | 0.356 |
| fixed_dense | 0.448 | 0.471 | 0.489 | 0.468 | 0.324 | 0.933 | 0.379 | 0 |
| pasal_dense | 0.724 | 0.624 | 0.69 | 0.631 | 0.53 | 0.933 | 0.138 | 0 |
| pasal_breadcrumb | 0.621 | 0.609 | 0.632 | 0.603 | 0.536 | 0.9 | 0.207 | 0 |
| pasal_hybrid | 0.655 | 0.636 | 0.638 | 0.626 | 0.536 | 0.967 | 0.241 | 0 |
| pasal_calc | 0.586 | 0.575 | 0.598 | 0.569 | 0.548 | 0.9 | 0.207 | 0 |
