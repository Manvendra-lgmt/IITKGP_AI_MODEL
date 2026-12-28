# Tests on little-known novels

The hackathon uses two famous novels that an LLM largely knows already. These tests ask whether the checker works on
books it is unlikely to know.

**Cases.** Matched pairs. Each pair is one invented backstory with a single detail swapped, so one half agrees with the
book and the other clashes with it, and the wording gives no clue to the label. Every case carries the line from the
book that decides it.

| Folder | Novel | Pairs | Role |
|---|---|---|---|
| [`borough_treasurer/`](borough_treasurer/) | *The Borough Treasurer*, J. S. Fletcher, 1921 | 32 | First test of the old checker, which failed it. Then used to choose the new checker's settings |
| [`barranca/`](barranca/) | *The Mystery of the Barranca*, Herman Whitaker, 1913 | 40 | Final test of the new checker. Not used for any choice |

Both texts are plain-text conversions of public-domain Standard Ebooks editions
([Fletcher](https://github.com/standardebooks/j-s-fletcher_the-borough-treasurer),
[Whitaker](https://github.com/standardebooks/herman-whitaker_the-mystery-of-the-barranca)).

**Weak point.** Claude, the AI model that wrote this code, also wrote the cases and labels. The quotes let anyone
check them, but nobody independent has.

## Plan for the final test, committed before the run

- **Locked:** the cases, the analysis code, the prompt, the search (eight passages, five-passage window around each mention), the model (Gemma 4 12B) and the cut-off.
- **Cut-off:** fitted on the 80 hackathon rows and the 64 development cases. Nothing from the new novel.
- **Main result:** balanced accuracy of the shipped checker, where 50% is chance.
- **Also reported:** AUC and pairs ranked correctly with no passages, with retrieved passages, and with the right passage handed over; how often the search found that passage; and the old checker on the same cases.
- **One run.** Whatever comes out is published.

## What came out

| | Old checker | New checker |
|---|---|---|
| Balanced accuracy | 51.2% (50%–54%) | **70.0%** (61%–79%) |
| AUC with retrieved passages | 0.59 (0.50–0.69) | 0.69 (0.57–0.80) |
| Pairs ranked correctly | 30 of 40 | 29 of 40 |
| Deciding passage found | 36% | 54% |

Full tables: [`barranca/results.md`](barranca/results.md), and the old checker's first test in [`borough_treasurer/results.md`](borough_treasurer/results.md).

*The Mystery of the Barranca* is now used up as a test. If any setting is changed because of these results, a fresh novel is needed.

## Reproduce

```bash
python -m experiments.unseen_novel report barranca   # tables from the saved scores, seconds
python -m experiments.unseen_novel run barranca      # LLM scores again, about 75 minutes on 4 CPUs
```

The old checker's scores come from commit `98b4d18` with the new novel's character nicknames added to `ALIASES`.
