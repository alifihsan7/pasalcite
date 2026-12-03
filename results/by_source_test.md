Results on test by question source (same runs as the other test tables)

## claude

| experiment | n ans/unans | recall@5 | answer_acc | cite_f1 | abstain_acc | false_abstain | invalid_cite | faithfulness |
|---|---|---|---|---|---|---|---|---|
| no_retrieval | 16/3 | - | 0.875 | 0.823 | 1.000 | 0.062 | 0.105 | - |
| fixed_dense | 16/3 | 0.750 | 0.625 | 0.635 | 1.000 | 0.250 | 0.000 | 1.000 |
| pasal_dense | 16/3 | 0.875 | 0.938 | 0.823 | 1.000 | 0.000 | 0.000 | 0.908 |
| pasal_breadcrumb | 16/3 | 0.875 | 0.875 | 0.823 | 1.000 | 0.062 | 0.000 | 0.937 |
| pasal_hybrid | 16/3 | 0.844 | 0.875 | 0.838 | 1.000 | 0.062 | 0.000 | 0.913 |
| pasal_calc | 16/3 | 0.875 | 0.875 | 0.823 | 1.000 | 0.062 | 0.000 | 0.987 |

## real

| experiment | n ans/unans | recall@5 | answer_acc | cite_f1 | abstain_acc | false_abstain | invalid_cite | faithfulness |
|---|---|---|---|---|---|---|---|---|
| no_retrieval | 13/27 | - | 0.769 | 0.502 | 0.519 | 0.231 | 0.475 | - |
| fixed_dense | 13/27 | 0.474 | 0.231 | 0.262 | 0.926 | 0.538 | 0.000 | 0.991 |
| pasal_dense | 13/27 | 0.526 | 0.462 | 0.394 | 0.926 | 0.308 | 0.000 | 0.903 |
| pasal_breadcrumb | 13/27 | 0.449 | 0.308 | 0.333 | 0.889 | 0.385 | 0.000 | 0.965 |
| pasal_hybrid | 13/27 | 0.590 | 0.385 | 0.365 | 0.963 | 0.462 | 0.000 | 0.896 |
| pasal_calc | 13/27 | 0.449 | 0.231 | 0.256 | 0.889 | 0.385 | 0.000 | 0.985 |
