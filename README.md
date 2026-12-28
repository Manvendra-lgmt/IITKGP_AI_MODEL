# Backstory checker

Given a whole novel and a newly invented backstory for one of its characters, decide whether the backstory
**contradicts** the novel, and show the passages behind the decision. Built for the Kharagpur Data Science
Hackathon 2026 (KDSH, IIT Kharagpur). Everything runs on a laptop-class CPU. No API key is needed.

On an obscure 1913 novel it had never been tuned on, it scored **70% balanced accuracy** (95% CI 61%–79%; chance is 50%).
On the hackathon's own 80 rows it scored only 57%, which is not clearly better than chance. Both results are below.

**[See four worked examples](docs/example_run.md)**: two clear successes, one near coin-flip and one mistake.

## How it works

```mermaid
flowchart LR
    A[Backstory] --> B[Split into claims]
    N[Novel<br/>up to 12,000 passages] --> C
    B --> C[Search passages about<br/>this character:<br/>BM25 + embeddings]
    C --> D[Gemma 4 12B judges<br/>the backstory against<br/>the best eight]
    D --> F[Calibrated cut-off]
    F --> G[Verdict + cited passages]
```

1. **Split.** The novel becomes overlapping four-sentence passages that never cross a chapter. The backstory becomes single claims.
2. **Search.** For each claim, keyword search (BM25) and sentence embeddings each rank the passages that mention the character or sit within five passages of a mention. The two rankings are merged, and the best eight passages are kept.
3. **Judge.** A local open LLM is asked whether the backstory contradicts the novel, given those passages. The score is the model's own odds of "Yes" against "No", so it is a number and is repeatable.
4. **Decide.** Those raw odds sit far below 0.5, so a small logistic regression learns the cut-off from 144 labelled rows.

## Example

> **Backstory (Faria, *The Count of Monte Cristo*):** Suspected again in 1815, he was re-arrested and shipped to the Château d'If, this time for life.
>
> **Top passage, chapter 16:** "I am the Abbé Faria, and have been imprisoned as you know in this Château d'If since the year 1811…"
>
> **Verdict:** contradicts (0.66, where 0.5 or more means contradicts)

## Results

Two tests, two different answers. The old checker is this project's previous version (Qwen3-8B, a narrower search, and a verdict that also used the LLM's answer without passages).

| Balanced accuracy (95% CI) | Old checker | **New checker** |
|---|---|---|
| Little-known novel, 80 cases, never used for tuning | 51.2% (50%–54%) | **70.0%** (61%–79%) |
| Hackathon rows, 80, two famous novels, cross-validated | 67.0% (57%–78%) | **56.8%** (45%–71%) |

### On a little-known novel

*The Mystery of the Barranca* (1913), 40 matched pairs of backstories that differ in one detail. The cases, settings and analysis were [committed before the single run](benchmark/README.md).

| What the LLM was given | Pairs ranked correctly: old | Pairs: new | AUC: old | AUC: new |
|---|---|---|---|---|
| No passages | 26 of 40 | 20 of 40 | 0.56 | 0.54 |
| **Passages it found itself** | 30 of 40 | 29 of 40 | 0.59 | **0.69** |
| The right passage | 31 of 40 | 37 of 40 | 0.80 | 0.94 |

- **The new checker works from the book, not from memory.** Passages raise its AUC by 0.15 (95% CI +0.02 to +0.28).
- **It is cautious.** It caught 50% of contradictions and wrongly flagged 10% of consistent backstories.
- **Search is the bottleneck.** It found the deciding passage in 54% of cases (old: 36%). Handed that passage, the LLM ranks 37 of 40 pairs correctly.
- **The gain over the old checker is clear in verdicts, not in ranking.** Balanced accuracy rose by 19 points (95% CI +10 to +28). The AUC gain of 0.10 is within noise (95% CI −0.04 to +0.23), and the two are level on pairs. Much of the gain is therefore probably a cut-off that carries over to a new book: the old one called almost everything consistent.

### On the hackathon rows

80 labelled rows, 29 of them contradictions. Five-fold cross-validation, averaged over 20 shuffles; no row is scored by a cut-off that was fitted on it.

| Model | Accuracy (95% CI) | Balanced accuracy (95% CI) | Macro F1 | AUC |
|---|---|---|---|---|
| Always "consistent" | 63.7% (54%–74%) | 50.0% (50%–50%) | 0.39 | 0.50 |
| Backstory wording only, no LLM, no novel | 50.9% (42%–60%) | 45.5% (38%–54%) | 0.45 | 0.43 |
| Retrieval + contradiction model (first attempt) | 51.2% (42%–60%) | 50.9% (41%–61%) | 0.50 | 0.51 |
| LLM, no passages | 56.8% (47%–67%) | 58.8% (49%–70%) | 0.56 | 0.56 |
| **LLM, retrieved passages (this project)** | 59.4% (48%–72%) | 56.8% (45%–71%) | 0.57 | 0.62 |
| Same, tested on characters unseen in calibration | 61.3% (51%–74%) | 58.5% (47%–72%) | 0.58 | 0.63 |

- **This is weak.** The interval for balanced accuracy includes 50%. The LLM's untrained score does rank contradictions higher more often than chance (AUC 0.66, p = 0.006).
- **The old checker scored higher here** ([its table](results/qwen3-8b/metrics.md)). It did as well without any passages, so it was probably leaning on what Qwen remembers of two famous novels. That is a likely reason, not a proven one, and with 80 rows part of the drop may be noise.
- **The settings were not tuned back.** They were fixed before this number was seen, and changing them afterwards would have spoiled the test above.
- There is no official test score, because I do not have the labels for the 60 test rows. Predictions for them are in [`results/results.csv`](results/results.csv).

### What was tried first

The first attempt used a standard contradiction model instead of an LLM. It scored at chance because it calls unrelated passages "contradictions". It is kept in [`experiments/nli_baseline.py`](experiments/nli_baseline.py).

## Run it yourself

Needs Python 3.13 (the version tested), 8 GB of disk and a machine with 16 GB of memory (it uses 9 to 14). Installing `llama-cpp-python` compiles C++ code, so a compiler is needed.

```bash
pip install -r requirements.txt
python -m pytest                 # 3 seconds, no downloads
python -m backstory.download     # models: 7.2 GB
```

Put the novels in place as described in [`data/README.md`](data/README.md), then check any backstory (one to two minutes; about five the first time a long novel is used):

```bash
python -m backstory check --book "The Count of Monte Cristo" --character Faria \
  --text "Suspected again in 1815, he was re-arrested and shipped to the Château d'If."
```

With the hackathon CSVs as well: `python -m backstory evaluate` rebuilds the results table from the saved scores in seconds, `score` recomputes those scores (about an hour on 4 CPUs), `predict` writes the submission file, and `demo` rebuilds the worked examples.

For another novel, add `data/novels/<title>.txt`. If a character has nicknames, list them in `ALIASES` in `backstory/novel.py`.

## Limits

- It is a research prototype. It misses half the contradictions on an unfamiliar novel, and only one such novel has been tested since the settings were fixed.
- Claude, the AI model that wrote this code, also wrote the little-known-novel cases and their labels. Each cites its deciding line, but nobody independent has checked them.
- The search can find the right scene and miss the decisive line (example 3).
- The LLM's written reason is produced after the verdict and will defend a wrong one (example 4) or give a poor reason for a right one (example 3).
- Dates and ages are left to the LLM. There is no explicit timeline check.

## Credits

This is a ground-up rewrite of our KDSH 2026 Round 1 entry by team Paradigm Partners,
[ParadigmPartners_KDSH](https://github.com/RidhamGupta1201/ParadigmPartners_KDSH). The original notebook had the idea
of claims, retrieval and LLM scoring, but did not run from start to finish and reported no measured results. This
version shares no code with it.

Models: [Gemma 4 12B](https://hub.docker.com/r/ai/gemma4) (Apache 2.0) and all-MiniLM-L6-v2 (Apache 2.0).
