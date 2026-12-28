| Model | Accuracy (95% CI) | Balanced accuracy (95% CI) | Macro F1 | AUC |
|---|---|---|---|---|
| Always "consistent" | 63.7% (54%–74%) | 50.0% (50%–50%) | 0.39 | 0.50 |
| Backstory wording only, no LLM, no novel | 50.9% (42%–60%) | 45.5% (38%–54%) | 0.45 | 0.43 |
| Retrieval + contradiction model (first attempt) | 51.2% (42%–60%) | 50.9% (41%–61%) | 0.50 | 0.51 |
| LLM, retrieved passages only | 62.9% (53%–73%) | 64.3% (54%–75%) | 0.62 | 0.63 |
| LLM, no passages only | 68.9% (60%–80%) | 68.4% (58%–80%) | 0.68 | 0.68 |
| **LLM, both views (this project)** | 67.3% (58%–78%) | 67.0% (57%–78%) | 0.66 | 0.67 |
| Same, tested on characters unseen in calibration | 68.8% (59%–80%) | 68.8% (59%–80%) | 0.68 | 0.68 |

Untrained LLM score (sum of both views): AUC 0.70 (95% CI 0.58–0.82), permutation p = 0.002.
