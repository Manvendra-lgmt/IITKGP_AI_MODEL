"""Does retrieval help on a novel the LLM does not already know?

32 matched pairs about "The Borough Treasurer" (J. S. Fletcher, 1921). Both halves of a pair are
the same invented backstory with one detail swapped, so wording gives no clue to the label. The
design and cases were committed before the LLM saw them; the cut-off is the one learned from the
hackathon data.

python -m experiments.unseen_novel run        LLM scores (about an hour on 4 CPUs)
python -m experiments.unseen_novel report     tables from the saved scores
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binomtest
from sklearn.metrics import balanced_accuracy_score, roc_auc_score

from backstory.__main__ import SCORES, VIEWS
from backstory.evaluate import classifier, log_odds
from backstory.judge import Judge
from backstory.pipeline import Checker

BOOK, FOLDER = "The Borough Treasurer", Path("benchmark")
NAMES = {"without_novel": "LLM, no passages", "with_novel": "LLM, retrieved passages",
         "with_answer": "LLM, handed the right passage"}


def flat(text):
    """Passages have titles like 'Mr.' shortened, so compare without full stops."""
    return " ".join(text.replace(".", "").split())


def quoted(passages, quote):
    return [p for p in passages if flat(quote) in flat(p.text)]


def run():
    checker = Checker(FOLDER / "novels", judge=Judge(cache="cache/llm_unseen.json"))
    everything, rows = checker.retriever(BOOK).passages, []
    for n, c in enumerate(json.loads((FOLDER / "cases.json").read_text(encoding="utf-8")), 1):
        case = (BOOK, c["character"], c["backstory"])
        found = checker.evidence(*case)
        answer = quoted(everything, c["quote"])[:1]
        if not answer:
            raise RuntimeError(f"no passage holds the quote for pair {c['pair']}")
        ask = checker.judge.probability
        rows.append([c["pair"], c["label"], c["character"], int(bool(quoted(found, c["quote"]))),
                     ask(*case, []), ask(*case, found), ask(*case, answer)])
        print(n, *rows[-1], flush=True)
    pd.DataFrame(rows, columns=["pair", "label", "character", "quote_found", *NAMES]).to_csv(
        FOLDER / "scores.csv", index=False)


def pair_wins(d, view):
    """Pairs where the contradicting half scored higher (ties count half)."""
    t = d.pivot(index="pair", columns="label", values=view)
    return ((t.contradict > t.consistent) + 0.5 * (t.contradict == t.consistent)).to_numpy()


def report():
    d = pd.read_csv(FOLDER / "scores.csv")
    y, saved = (d.label == "contradict").astype(int).to_numpy(), pd.read_csv(SCORES)
    rng, pairs = np.random.default_rng(0), d.pair.unique()
    draws = [np.concatenate([np.flatnonzero(d.pair == p) for p in rng.choice(pairs, len(pairs))])
             for _ in range(2000)]
    lines = ["| View | Right half of the pair scored higher | AUC (95% CI) |", "|---|---|---|"]
    auc = {}
    for view, name in NAMES.items():
        wins, s = pair_wins(d, view), d[view].to_numpy()
        auc[view] = np.array([roc_auc_score(y[i], s[i]) for i in draws])
        low, high = np.percentile(auc[view], [2.5, 97.5])
        p = binomtest(int(np.floor(wins.sum())), len(wins), alternative="greater").pvalue
        lines.append(f"| {name} | {wins.sum():g} of {len(wins)} (p = {p:.2g}) | "
                     f"{roc_auc_score(y, s):.2f} ({low:.2f}–{high:.2f}) |")
    gain = auc["with_novel"] - auc["without_novel"]
    low, high = np.percentile(gain, [2.5, 97.5])
    real = roc_auc_score(y, d.with_novel) - roc_auc_score(y, d.without_novel)
    lines += ["", f"Gain in AUC from retrieved passages: {real:+.2f} (95% CI {low:+.2f} to {high:+.2f}).", "",
              f"The search found the deciding passage in {d.quote_found.mean():.0%} of cases.", ""]
    shipped = classifier().fit(log_odds(saved[VIEWS].to_numpy()), saved.contradicts)
    guess = shipped.predict(log_odds(d[["with_novel", "without_novel"]].to_numpy()))
    boot = np.percentile([balanced_accuracy_score(y[i], guess[i]) for i in draws], [2.5, 97.5])
    lines += [f"Shipped checker, cut-off unchanged: {balanced_accuracy_score(y, guess):.1%} balanced accuracy "
              f"(95% CI {boot[0]:.0%}–{boot[1]:.0%}); it caught {guess[y == 1].mean():.0%} of contradictions "
              f"and wrongly flagged {guess[y == 0].mean():.0%} of consistent cases."]
    text = "\n".join(lines) + "\n"
    (FOLDER / "results.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
