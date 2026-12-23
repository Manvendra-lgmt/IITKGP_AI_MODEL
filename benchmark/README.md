# Test on a little-known novel

**Question.** On the hackathon's two famous novels, showing the LLM passages did not improve accuracy. Is that
because it already knows those books?

**Novel.** *The Borough Treasurer* by J. S. Fletcher (1921), from the public-domain
[Standard Ebooks edition](https://github.com/standardebooks/j-s-fletcher_the-borough-treasurer), converted to plain text.

**Cases.** 32 matched pairs in [`cases.json`](cases.json). Each pair is one invented backstory with a single detail
swapped, so one half agrees with the book and the other clashes with it. Every case carries the line from the book
that decides it.

**Fixed before the run.** The cases, the analysis code, and the main comparison: AUC with retrieved passages against
AUC without. The prompt, search settings and cut-off are the ones already used for the hackathon data.

**Weak point.** Claude, the AI model that wrote this code, also wrote the cases and labels. The quotes let anyone
check them, but nobody independent has.

## Result: the checker does not transfer

| View | Right half of the pair scored higher | AUC (95% CI) |
|---|---|---|
| LLM, no passages | 20 of 32 (p = 0.11) | 0.56 (0.49–0.65) |
| LLM, retrieved passages | 18 of 32 (p = 0.3) | 0.55 (0.44–0.67) |
| LLM, handed the right passage | 24 of 32 (p = 0.0035) | 0.70 (0.57–0.81) |

Gain in AUC from retrieved passages: -0.01 (95% CI -0.13 to +0.11).

The search found the deciding passage in 56% of cases.

Shipped checker, cut-off unchanged: 51.6% balanced accuracy (95% CI 50%–55%); it caught 9% of contradictions and wrongly flagged 6% of consistent cases.

- **Retrieval did not help here either.** The guess that it would matter on an unfamiliar book was wrong, at least for this search and this LLM.
- **The shipped checker is at chance on this book.** The cut-off learned from the hackathon rows does not carry over: it calls almost everything consistent. The two sets of cases also differ in style, so not all of the drop is down to the novel being unfamiliar.
- **The search is half the problem.** It put the deciding passage in front of the LLM in only 56% of cases.
- **The LLM is the other half.** Handed the right passage, it did better than chance but still ranked 8 of 32 pairs the wrong way round. For example, given the line saying the partners came from "the extreme South of England", it did not object to Cotherstone growing up in Highmarket, in the North.

Looking further after the run (exploratory, small numbers): in the 15 pairs where the search found the deciding passage
for both halves, the LLM with passages still ranked only 9 correctly.

32 pairs is a small sample, so a modest benefit from retrieval, up to about 0.11 in AUC, cannot be ruled out.

**Correction during the run.** The first attempt was stopped after four cases because scores were rounded to five
decimals, which tied most no-passage scores at zero. Only the rounding changed, and the run restarted from the beginning.

## Reproduce

```bash
python -m experiments.unseen_novel report   # seconds, from scores.csv
python -m experiments.unseen_novel run      # about 65 minutes on 4 CPUs, needs the models
```
