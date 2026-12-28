"""Does the checker work on novels the LLM is unlikely to know?

Matched pairs: both halves are the same invented backstory with one detail swapped, so wording gives no
clue to the label. Each novel's cases were committed before the LLM first saw them.

python -m experiments.unseen_novel run barranca        LLM scores
python -m experiments.unseen_novel report barranca     tables from the saved scores
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binomtest
from sklearn.metrics import balanced_accuracy_score, roc_auc_score

from backstory.__main__ import VIEWS, calibration_rows
from backstory.evaluate import classifier, log_odds
from backstory.judge import Judge
from backstory.pipeline import Checker

ROOT = Path("benchmark")
OLD_SCORES = Path("results/qwen3-8b/scores_train.csv")
# folder: (title, [(checker, scores file, which cut-off it uses)])
BOOKS = {"borough_treasurer": ("The Borough Treasurer", [("Old checker (Qwen3-8B)", "scores.csv", "old")]),
         "barranca": ("The Mystery of the Barranca", [("New checker (Gemma 4 12B)", "scores.csv", "new"),
                                                      ("Old checker (Qwen3-8B)", "scores_qwen3-8b.csv", "old")])}
NAMES = {"without_novel": "LLM, no passages", "with_novel": "LLM, retrieved passages",
         "with_answer": "LLM, handed the right passage"}


def flat(text):
    """Passages have titles like 'Mr.' shortened, so compare without full stops."""
    return " ".join(text.replace(".", "").split())


def quoted(passages, quote):
    return [p for p in passages if flat(quote) in flat(p.text)]


def run(name):
    book, folder = BOOKS[name][0], ROOT / name
    checker = Checker(ROOT / "novels", judge=Judge(cache=f"cache/llm_{name}.json"))
    everything, rows = checker.retriever(book).passages, []
    for n, c in enumerate(json.loads((folder / "cases.json").read_text(encoding="utf-8")), 1):
        case = (book, c["character"], c["backstory"])
        found = checker.evidence(*case)
        answer = quoted(everything, c["quote"])[:1]
        if not answer:
            raise RuntimeError(f"no passage holds the quote for pair {c['pair']}")
        ask = checker.judge.probability
        rows.append([c["pair"], c["label"], c["character"], int(bool(quoted(found, c["quote"]))),
                     ask(*case, []), ask(*case, found), ask(*case, answer)])
        print(n, *rows[-1], flush=True)
    pd.DataFrame(rows, columns=["pair", "label", "character", "quote_found", *NAMES]).to_csv(
        folder / "scores.csv", index=False)


def pair_wins(d, view):
    """Pairs where the contradicting half scored higher (ties count half)."""
    t = d.pivot(index="pair", columns="label", values=view)
    return ((t.contradict > t.consistent) + 0.5 * (t.contradict == t.consistent)).to_numpy()


def balanced(y, guess):
    return balanced_accuracy_score(y, guess)


def describe(d, y, draws, guess):
    """Tables for one checker."""
    lines = ["| View | Right half of the pair scored higher | AUC (95% CI) |", "|---|---|---|"]
    auc = {}
    for view, title in NAMES.items():
        wins, s = pair_wins(d, view), d[view].to_numpy()
        auc[view] = np.array([roc_auc_score(y[i], s[i]) for i in draws])
        low, high = np.percentile(auc[view], [2.5, 97.5])
        p = binomtest(int(np.floor(wins.sum())), len(wins), alternative="greater").pvalue
        lines.append(f"| {title} | {wins.sum():g} of {len(wins)} (p = {p:.2g}) | "
                     f"{roc_auc_score(y, s):.2f} ({low:.2f}–{high:.2f}) |")
    gain = auc["with_novel"] - auc["without_novel"]
    low, high = np.percentile(gain, [2.5, 97.5])
    real = roc_auc_score(y, d.with_novel) - roc_auc_score(y, d.without_novel)
    lines += ["", f"Gain in AUC from retrieved passages: {real:+.2f} (95% CI {low:+.2f} to {high:+.2f}).", "",
              f"The search found the deciding passage in {d.quote_found.mean():.0%} of cases.", ""]
    boot = np.percentile([balanced(y[i], guess[i]) for i in draws], [2.5, 97.5])
    lines += [f"Shipped checker, cut-off unchanged: {balanced(y, guess):.1%} balanced accuracy "
              f"(95% CI {boot[0]:.0%}–{boot[1]:.0%}); it caught {guess[y == 1].mean():.0%} of contradictions "
              f"and wrongly flagged {guess[y == 0].mean():.0%} of consistent cases."]
    return lines


def verdicts(d, version):
    """Each checker's own cut-off: the old one used both views, the new one only the passages."""
    if version == "old":
        saved = pd.read_csv(OLD_SCORES)
        return classifier().fit(log_odds(saved[VIEWS].to_numpy()), saved.contradicts).predict(
            log_odds(d[["with_novel", "without_novel"]].to_numpy()))
    raw, contradicts = calibration_rows()
    model = classifier().fit(log_odds(raw).reshape(-1, 1), contradicts)
    return model.predict(log_odds(d[["with_novel"]].to_numpy()))


def report(name):
    folder, lines, results = ROOT / name, [], []
    for title, file, version in BOOKS[name][1]:
        d = pd.read_csv(folder / file)
        y = (d.label == "contradict").astype(int).to_numpy()
        rng, pairs = np.random.default_rng(0), d.pair.unique()
        draws = [np.concatenate([np.flatnonzero(d.pair == p) for p in rng.choice(pairs, len(pairs))])
                 for _ in range(2000)]
        guess = verdicts(d, version)
        lines += ([f"### {title}", ""] if len(BOOKS[name][1]) > 1 else []) + describe(d, y, draws, guess) + [""]
        results.append((d.with_novel.to_numpy(), guess))
    if len(results) > 1:
        (s1, g1), (s0, g0) = results
        lines += ["### New minus old, same cases", ""]
        for what, f, a, b in (("AUC with retrieved passages", roc_auc_score, s1, s0),
                              ("Balanced accuracy", balanced, g1, g0)):
            low, high = np.percentile([f(y[i], a[i]) - f(y[i], b[i]) for i in draws], [2.5, 97.5])
            lines += [f"- {what}: {f(y, a) - f(y, b):+.2f} (95% CI {low:+.2f} to {high:+.2f})"]
        lines += [""]
    text = "\n".join(lines)
    (folder / "results.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]](sys.argv[2])
