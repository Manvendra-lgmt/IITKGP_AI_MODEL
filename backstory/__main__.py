"""Command line.  python -m backstory {check,score,evaluate,predict,demo} --help"""
import argparse
import csv
import json
from pathlib import Path

import pandas as pd

from .evaluate import evaluate, table
from .judge import Judge
from .pipeline import Checker

TRAIN, SCORES = Path("data/train.csv"), Path("results/scores_train.csv")
DEVELOPMENT = Path("results/scores_development.csv")  # the novel the settings were chosen on
VIEWS = ["llm_with_novel", "llm_without_novel"]


def labelled():
    """Training rows joined to their saved LLM scores."""
    if not TRAIN.exists() or not SCORES.exists():
        raise SystemExit(f"need {TRAIN} and {SCORES}; see 'Run it yourself' in the README")
    return pd.read_csv(TRAIN).merge(pd.read_csv(SCORES), on="id", validate="one_to_one")


def calibration_rows():
    """Every labelled score the cut-off is learned from: hackathon rows plus the development novel."""
    saved = pd.concat([pd.read_csv(SCORES), pd.read_csv(DEVELOPMENT)])
    return saved[VIEWS[0]].to_numpy(), saved.contradicts.to_numpy()


def calibrated_checker():
    """A checker whose cut-off comes from the saved scores; no hackathon data needed."""
    checker = Checker(judge=Judge(cache="cache/llm.json"))
    checker.calibrate(*calibration_rows())
    return checker


def score(_):
    """Ask the LLM about every training row, with and without the novel (about 70 minutes on 4 CPUs)."""
    checker, out = Checker(judge=Judge(cache="cache/llm.json")), []
    for r in pd.read_csv(TRAIN).itertuples():
        case = (r.book_name, r.char, r.content)
        views = [checker.judge.probability(*case, shown) for shown in (checker.evidence(*case), [])]
        out.append([r.id, int(r.label == "contradict"), *views])
        print(len(out), *out[-1], flush=True)
    SCORES.parent.mkdir(exist_ok=True)
    pd.DataFrame(out, columns=["id", "contradicts", *VIEWS]).to_csv(
        SCORES, index=False)


def run_evaluate(_):
    rows = labelled()
    nli = Path("results/nli_features.csv")
    nli = rows[["id"]].merge(pd.read_csv(nli), on="id").drop(columns="id") if nli.exists() else None
    report = evaluate(rows.contradicts, rows.char, rows.content, rows[VIEWS].to_numpy(), nli)
    Path("results/metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    low, high = report["zero_shot_auc_95ci"]
    text = (f"{table(report)}\n\nUntrained LLM score: AUC {report['zero_shot_auc']:.2f} "
            f"(95% CI {low:.2f}–{high:.2f}), permutation p = {report['zero_shot_p']:.3f}.\n")
    Path("results/metrics.md").write_text(text)
    print(text)


def predict(args):
    """Write the submission file: 1 = consistent, 0 = contradict."""
    checker = calibrated_checker()
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        out = csv.writer(f)
        out.writerow(["id", "prediction", "p_contradict", "evidence_chapters"])
        for r in pd.read_csv(args.rows).itertuples():
            result = checker.check(r.book_name, r.char, r.content)
            chapters = " ".join(str(c) for c in sorted({p.chapter for p in result.evidence}))
            out.writerow([r.id, int(not result.contradicts), f"{result.probability:.3f}", chapters])
            f.flush()
            print(r.id, f"{result.probability:.3f}", flush=True)


def describe(checker, book, character, backstory):
    """One case, every step shown, as Markdown."""
    r = checker.check(book, character, backstory)
    reason = checker.judge.reason(r.contradicts, book, character, backstory, r.evidence)
    lines = [f"**Novel:** {book}  \n**Character:** {character}", "", f"> {backstory}", "",
             "**Step 1. Split into claims**", ""]
    lines += [f"{n}. {c}" for n, c in enumerate(r.claims, 1)]
    lines += ["", f"**Step 2. Retrieve passages about {character}**", ""]
    lines += [f"- **[{n}]** chapter {p.chapter}: {p.text}" for n, p in enumerate(r.evidence, 1)]
    lines += ["", "**Step 3. The LLM judges the backstory against those passages**", "",
              f"Raw P(contradicts): {r.raw:.3g}. "
              f"Calibrated: **{r.probability:.3f}** (0.5 or more means contradicts)", "",
              f"**Verdict: {'CONTRADICTS' if r.contradicts else 'CONSISTENT'}**", "",
              "**Step 4. The LLM's stated reason** (written after the verdict; may itself be wrong)", "",
              f"> {reason}"]
    return "\n".join(lines)


def check(args):
    print(describe(calibrated_checker(), args.book, args.character, args.text))


def demo(args):
    checker, parts = calibrated_checker(), []
    for case in json.loads(Path(args.cases).read_text(encoding="utf-8")):
        body = describe(checker, case["book"], case["character"], case["backstory"])
        parts.append(f"## {case['title']}\n\n{case['note']}\n\n{body}\n")
    text = "# Worked examples\n\nReal output of `python -m backstory demo`, not edited.\n\n" + "\n".join(parts)
    Path(args.out).write_text(text, encoding="utf-8")
    print(text)


def main():
    parser = argparse.ArgumentParser(prog="backstory", description="Check a character backstory against a novel.")
    sub = parser.add_subparsers(required=True)
    p = sub.add_parser("check", help="check one backstory")
    p.add_argument("--book", required=True, help="file name in data/novels, without .txt")
    p.add_argument("--character", required=True)
    p.add_argument("--text", required=True, help="the backstory")
    p.set_defaults(run=check)
    sub.add_parser("score", help="LLM scores for data/train.csv").set_defaults(run=score)
    sub.add_parser("evaluate", help="cross-validated results").set_defaults(run=run_evaluate)
    p = sub.add_parser("predict", help="submission file for unlabelled rows")
    p.add_argument("--rows", default="data/test.csv")
    p.add_argument("--out", default="results/results.csv")
    p.set_defaults(run=predict)
    p = sub.add_parser("demo", help="worked examples")
    p.add_argument("--cases", default="examples/cases.json")
    p.add_argument("--out", default="docs/example_run.md")
    p.set_defaults(run=demo)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
