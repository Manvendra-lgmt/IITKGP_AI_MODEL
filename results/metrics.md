| Model | Accuracy (95% CI) | Balanced accuracy (95% CI) | Macro F1 | AUC |
|---|---|---|---|---|
| Always "consistent" | 63.7% (54%–74%) | 50.0% (50%–50%) | 0.39 | 0.50 |
| Backstory wording only, no LLM, no novel | 50.9% (42%–60%) | 45.5% (38%–54%) | 0.45 | 0.43 |
| Retrieval + contradiction model (first attempt) | 51.2% (42%–60%) | 50.9% (41%–61%) | 0.50 | 0.51 |
| LLM, no passages | 56.8% (47%–67%) | 58.8% (49%–70%) | 0.56 | 0.56 |
| **LLM, retrieved passages (this project)** | 59.4% (48%–72%) | 56.8% (45%–71%) | 0.57 | 0.62 |
| Same, tested on characters unseen in calibration | 61.3% (51%–74%) | 58.5% (47%–72%) | 0.58 | 0.63 |

Untrained LLM score: AUC 0.66 (95% CI 0.54–0.78), permutation p = 0.006.
