"""Measure the checker on the labelled rows without letting a row score itself."""
import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import LeaveOneGroupOut, StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def classifier():
    """Turns the LLM's score into a verdict: logistic regression, balanced for class size."""
    return make_pipeline(StandardScaler(), LogisticRegression(alpha=10, class_weight="balanced"))


def log_odds(p):
    """Probabilities, one column per LLM view, as log odds."""
    p = np.clip(np.asarray(p, float), 1e-5, 1 - 1e-5)
    return np.log(p / (1 - p))


def text_only():
    """Sees the backstory but never the novel. Any score here is a clue in the wording."""
    return make_pipeline(TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True),
                         LogisticRegression(alpha=1, class_weight="balanced"))


def out_of_fold(model, x, y, repeats=20):
    """P(contradict) for each row from models that never saw it: one column per shuffle."""
    return np.column_stack([
        cross_val_predict(model, x, y, method="predict_proba",
                          cv=StratifiedKFold(5, shuffle=True, random_state=seed))[:, 1]
        for seed in range(repeats)])


def metrics(y, p):
    """Averages over shuffles; the interval resamples rows, the real source of doubt."""
    def score(i):
        guess = p[i] >= 0.5
        return [np.mean([f(y[i], g) for g in guess.T]) for f in (
            accuracy_score, balanced_accuracy_score,
            lambda a, b: f1_score(a, b, average="macro", zero_division=0))]
    rng = np.random.default_rng(0)
    boot = np.array([score(i)[:2] for i in (rng.integers(0, len(y), len(y)) for _ in range(300))
                     if 0 < y[i].sum() < len(y)])
    acc, bal, f1 = score(np.arange(len(y)))
    return {"accuracy": acc, "accuracy_95ci": np.percentile(boot[:, 0], [2.5, 97.5]).tolist(),
            "balanced_accuracy": bal, "balanced_95ci": np.percentile(boot[:, 1], [2.5, 97.5]).tolist(),
            "macro_f1": f1, "auc": float(np.mean([roc_auc_score(y, c) for c in p.T]))}


def zero_shot(y, score, rounds=5000):
    """AUC of the untrained LLM score, its 95% interval, and a one-sided permutation p-value."""
    rng, real = np.random.default_rng(0), roc_auc_score(y, score)
    boot = [roc_auc_score(y[i], score[i]) for i in (rng.integers(0, len(y), len(y)) for _ in range(rounds))
            if 0 < y[i].sum() < len(y)]
    fake = [roc_auc_score(rng.permutation(y), score) for _ in range(rounds)]
    return float(real), np.percentile(boot, [2.5, 97.5]).tolist(), (1 + sum(f >= real for f in fake)) / (rounds + 1)


def evaluate(y, characters, texts, llm, nli=None):
    """Compare the checker with baselines and with each of its two views alone.

    llm: two columns, P(contradicts) with and without the novel's passages."""
    y, characters, texts = np.asarray(y, int), np.asarray(characters), np.asarray(texts, object)
    x = log_odds(llm)
    runs = {"Always \"consistent\"": (DummyClassifier(strategy="most_frequent"), x),
            "Backstory wording only, no LLM, no novel": (text_only(), texts)}
    if nli is not None:
        runs["Retrieval + contradiction model (first attempt)"] = (classifier(), np.asarray(nli, float))
    runs["LLM, retrieved passages only"] = (classifier(), x[:, [0]])
    runs["LLM, no passages only"] = (classifier(), x[:, [1]])
    runs["**LLM, both views (this project)**"] = (classifier(), x)
    report = {"rows": len(y), "contradict_rows": int(y.sum()), "models": {
        name: metrics(y, out_of_fold(model, data, y)) for name, (model, data) in runs.items()}}
    unseen = cross_val_predict(classifier(), x, y, groups=characters, cv=LeaveOneGroupOut(),
                               method="predict_proba")[:, 1]
    report["models"]["Same, tested on characters unseen in calibration"] = metrics(y, unseen[:, None])
    report["zero_shot_auc"], report["zero_shot_auc_95ci"], report["zero_shot_p"] = zero_shot(y, x.sum(1))
    return report


def table(report):
    lines = ["| Model | Accuracy (95% CI) | Balanced accuracy (95% CI) | Macro F1 | AUC |",
             "|---|---|---|---|---|"]
    for name, m in report["models"].items():
        a, b = m["accuracy_95ci"], m["balanced_95ci"]
        lines.append(f"| {name} | {m['accuracy']:.1%} ({a[0]:.0%}–{a[1]:.0%}) | "
                     f"{m['balanced_accuracy']:.1%} ({b[0]:.0%}–{b[1]:.0%}) | "
                     f"{m['macro_f1']:.2f} | {m['auc']:.2f} |")
    return "\n".join(lines)
