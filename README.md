# Backstory checker

Given a whole novel and a newly invented backstory for one of its characters, decide whether the backstory
**contradicts** the novel, and show the passages behind the decision. Built for the Kharagpur Data Science
Hackathon 2026 (KDSH, IIT Kharagpur). Everything runs on a laptop-class CPU. No API key is needed.

> **Upgrade in progress.** The code now uses Gemma 4 12B and a wider search. The figures below are still the old
> Qwen3-8B checker's. The new checker's final test is [planned here](benchmark/README.md) and has not been run yet.

**[See four worked examples](docs/example_run.md)**: two it gets right and two it gets wrong.

## How it works

```mermaid
flowchart LR
    A[Backstory] --> B[Split into claims]
    N[Novel<br/>up to 12,000 passages] --> C
    B --> C[Search passages about<br/>this character:<br/>BM25 + embeddings]
    C --> D[Qwen3-8B judges<br/>with the passages]
    A --> E[Qwen3-8B judges<br/>without passages]
    D --> F[Calibrated cut-off]
    E --> F
    F --> G[Verdict + cited passages]
```

1. **Split.** The novel becomes overlapping four-sentence passages that never cross a chapter. The backstory becomes single claims.
2. **Search.** For each claim, keyword search (BM25) and sentence embeddings each rank the passages that mention the character. The two rankings are merged, and the best eight passages are kept.
3. **Judge.** A local open LLM is asked whether the backstory contradicts the novel, once with the passages and once without. The score is the model's own odds of "Yes" against "No", so it is a number and is repeatable.
4. **Decide.** Those raw odds sit far below 0.5, so a small logistic regression learns the cut-off from labelled rows.

## Example

> **Backstory (Faria, *The Count of Monte Cristo*):** Suspected again in 1815, he was re-arrested and shipped to the Château d'If, this time for life.
>
> **Top passage, chapter 16:** "I am the Abbé Faria, and have been imprisoned as you know in this Château d'If since the year 1811…"
>
> **Verdict:** contradicts (0.74)

## Results

The 80 labelled rows, 29 of them contradictions. Five-fold cross-validation, averaged over 20 shuffles; no row is scored by a cut-off that was fitted on it.

| Model | Accuracy (95% CI) | Balanced accuracy (95% CI) | Macro F1 | AUC |
|---|---|---|---|---|
| Always "consistent" | 63.7% (54%–74%) | 50.0% (50%–50%) | 0.39 | 0.50 |
| Backstory wording only, no LLM, no novel | 50.9% (42%–60%) | 45.5% (38%–54%) | 0.45 | 0.43 |
| Retrieval + contradiction model (first attempt) | 51.2% (42%–60%) | 50.9% (41%–61%) | 0.50 | 0.51 |
| LLM, retrieved passages only | 62.9% (53%–73%) | 64.3% (54%–75%) | 0.62 | 0.63 |
| LLM, no passages only | 68.9% (60%–80%) | 68.4% (58%–80%) | 0.68 | 0.68 |
| **LLM, both views (this project)** | 67.3% (58%–78%) | 67.0% (57%–78%) | 0.66 | 0.67 |
| Same, tested on characters unseen in calibration | 68.8% (59%–80%) | 68.8% (59%–80%) | 0.68 | 0.68 |

What this does and does not show:

- **There is real signal.** The LLM's score, before any training on labels, ranks contradictions above consistent rows more often than chance (p = 0.002).
- **It is modest.** It catches about 66% of contradictions and wrongly flags about 32% of consistent backstories. Balanced accuracy matters most here, because always answering "consistent" already gives 63.7% accuracy.
- **The passages did not improve accuracy.** The LLM did about as well without them, probably because it already knows these famous novels. The gap is within noise (difference in AUC: 95% CI −0.06 to +0.17). The passages do supply evidence a reader can check.
- **80 rows is very few.** The intervals are about 20 points wide. The combined version was chosen after seeing both views' scores, which slightly favours it.
- There is no official test score, because I do not have the labels for the 60 test rows. Predictions for them are in [`results/results.csv`](results/results.csv).

### On a little-known novel, it fails

I then tested the checker, unchanged, on *The Borough Treasurer* (1921), using 32 matched pairs of backstories that
differ in one detail. The cases and analysis were committed before the run.

| View | Contradicting half scored higher | AUC (95% CI) |
|---|---|---|
| LLM, no passages | 20 of 32 (p = 0.11) | 0.56 (0.49–0.65) |
| LLM, retrieved passages | 18 of 32 (p = 0.3) | 0.55 (0.44–0.67) |
| LLM, handed the right passage | 24 of 32 (p = 0.0035) | 0.70 (0.57–0.81) |

The shipped checker scored 51.6% balanced accuracy, which is chance. The search found the deciding passage in only 56%
of cases, and the LLM still misjudged a quarter of the pairs when handed that passage. So the 67% above should not be
expected on other books. Details, cases and limits: [`benchmark/`](benchmark/README.md).

### What was tried first

The first attempt used a standard contradiction model instead of an LLM. It scored at chance because it calls unrelated passages "contradictions". It is kept in [`experiments/nli_baseline.py`](experiments/nli_baseline.py).

## Run it yourself

Needs Python 3.13 (the version tested), 6 GB of disk and a machine with 16 GB of memory (it uses about 10). Installing `llama-cpp-python` compiles C++ code, so a compiler is needed.

```bash
pip install -r requirements.txt
python -m pytest                 # 3 seconds, no downloads
python -m backstory.download     # models: 5.1 GB
```

Put the novels in place as described in [`data/README.md`](data/README.md), then check any backstory (one to two minutes; about five the first time a long novel is used):

```bash
python -m backstory check --book "The Count of Monte Cristo" --character Faria \
  --text "Suspected again in 1815, he was re-arrested and shipped to the Château d'If."
```

With the hackathon CSVs as well: `python -m backstory evaluate` rebuilds the results table from the saved scores in seconds, `score` recomputes those scores (about 70 minutes on 4 CPUs), `predict` writes the submission file, and `demo` rebuilds the worked examples.

For another novel, add `data/novels/<title>.txt`. If a character has nicknames, list them in `ALIASES` in `backstory/novel.py`.

## Limits

- It is a research prototype. On the one unfamiliar novel tested, it did no better than chance.
- The search can find the right scene and miss the decisive line (example 3).
- The LLM's written reason is produced after the verdict and will defend a wrong one (examples 3 and 4).
- Dates and ages are left to the LLM. There is no explicit timeline check.

## Credits

This is a ground-up rewrite of our KDSH 2026 Round 1 entry by team Paradigm Partners,
[ParadigmPartners_KDSH](https://github.com/RidhamGupta1201/ParadigmPartners_KDSH). The original notebook had the idea
of claims, retrieval and LLM scoring, but did not run from start to finish and reported no measured results. This
version shares no code with it.

Models: [Qwen3-8B](https://hub.docker.com/r/ai/qwen3) (Apache 2.0) and all-MiniLM-L6-v2 (Apache 2.0).
