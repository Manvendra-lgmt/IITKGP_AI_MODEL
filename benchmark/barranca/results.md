### New checker (Gemma 4 12B)

| View | Right half of the pair scored higher | AUC (95% CI) |
|---|---|---|
| LLM, no passages | 20 of 40 (p = 0.56) | 0.54 (0.46–0.63) |
| LLM, retrieved passages | 29 of 40 (p = 0.0032) | 0.69 (0.57–0.80) |
| LLM, handed the right passage | 37 of 40 (p = 9.7e-09) | 0.94 (0.87–0.98) |

Gain in AUC from retrieved passages: +0.15 (95% CI +0.02 to +0.28).

The search found the deciding passage in 54% of cases.

Shipped checker, cut-off unchanged: 70.0% balanced accuracy (95% CI 61%–79%); it caught 50% of contradictions and wrongly flagged 10% of consistent cases.

### Old checker (Qwen3-8B)

| View | Right half of the pair scored higher | AUC (95% CI) |
|---|---|---|
| LLM, no passages | 26 of 40 (p = 0.04) | 0.56 (0.48–0.65) |
| LLM, retrieved passages | 30 of 40 (p = 0.0011) | 0.59 (0.50–0.69) |
| LLM, handed the right passage | 31 of 40 (p = 0.00034) | 0.80 (0.70–0.89) |

Gain in AUC from retrieved passages: +0.03 (95% CI -0.08 to +0.15).

The search found the deciding passage in 36% of cases.

Shipped checker, cut-off unchanged: 51.2% balanced accuracy (95% CI 50%–54%); it caught 5% of contradictions and wrongly flagged 2% of consistent cases.

### New minus old, same cases

- AUC with retrieved passages: +0.10 (95% CI -0.04 to +0.23)
- Balanced accuracy: +0.19 (95% CI +0.10 to +0.28)
