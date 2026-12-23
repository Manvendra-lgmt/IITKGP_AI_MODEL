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
