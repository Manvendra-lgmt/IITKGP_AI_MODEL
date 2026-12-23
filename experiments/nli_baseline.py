"""First attempt, kept because it failed: retrieval + an off-the-shelf contradiction model.

roberta-large-mnli calls passages that are merely unrelated "contradictions", so its scores do
not separate the labels (see README). Needs: pip install torch transformers safetensors
Run: python -m experiments.nli_baseline   (writes results/nli_features.csv)
"""
import collections
import hashlib
import json
import pickle
import types
from pathlib import Path

import numpy as np
import pandas as pd

from backstory.download import fetch
from backstory.models import MODELS
from backstory.novel import split_claims, aliases
from backstory.pipeline import Checker

HF = "https://s3.amazonaws.com/models.huggingface.co/bert/"
FILES = {
    "config.json": (HF + "roberta-large-mnli-config.json", "8257a87d5b4677a17c727ffcd4d1bbc9f0dd4b6ec4e0e2a5af30f94a5e253464"),
    "vocab.json": (HF + "roberta-large-vocab.json", "9e7f63c2d15d666b52e21d250d2e513b87c9b713cfa6987a82ed89e5e6e50655"),
    "merges.txt": (HF + "roberta-large-merges.txt", "1ce1664773c50f3e0cc8842619a93edc4624525b728b188a9e0be33b7726adc5"),
    "pytorch_model.bin": (HF + "roberta-large-mnli-pytorch_model.bin",
                          "5a7be848f7dd81983947515b3209f9b4960d06eac3dde368b1aa7a4b8c0b08b7"),
}
FEATURES = ["max_contradiction", "mean_contradiction", "max_entailment", "mean_similarity", "claims"]


class TensorsOnly(pickle.Unpickler):
    """The NLI checkpoint is a pre-2020 pickle. Refuse anything but tensors in it."""

    def find_class(self, module, name):
        if (module, name) == ("collections", "OrderedDict"):
            return collections.OrderedDict
        if (module, name) in {("torch._utils", "_rebuild_tensor_v2"), ("torch", "FloatStorage"),
                              ("torch", "LongStorage")}:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"refusing to load {module}.{name}")


def convert(source, target):
    """Rewrite the old checkpoint as safetensors, which cannot carry code."""
    import torch
    from safetensors.torch import save_file
    safe_pickle = types.SimpleNamespace(Unpickler=TensorsOnly, __name__="safe_pickle",
                                        load=lambda f, **kw: TensorsOnly(f, **kw).load())
    state = torch.load(source, map_location="cpu", pickle_module=safe_pickle, weights_only=False)
    save_file({k: v.clone().contiguous() for k, v in state.items()}, target)


def download(folder):
    weights = folder / "model.safetensors"
    for name, (url, sha256) in FILES.items():
        if not (name.endswith(".bin") and weights.exists()):
            fetch(url, folder / name, sha256)
    if not weights.exists():
        convert(folder / "pytorch_model.bin", weights)


class NLI:
    """roberta-large-mnli: P(contradiction, neutral, entailment) of a claim given a passage."""

    def __init__(self, folder=None, cache=None):
        self.folder = Path(folder or MODELS / "nli")
        self.cache_path = Path(cache) if cache else None
        self.cache = {}
        if self.cache_path and self.cache_path.exists():
            self.cache = json.loads(self.cache_path.read_text())
        self.model = None

    def _load(self):
        import torch
        from safetensors.torch import load_file
        from transformers import RobertaConfig, RobertaForSequenceClassification, RobertaTokenizerFast
        self.torch = torch
        self.tokenizer = RobertaTokenizerFast(vocab=str(self.folder / "vocab.json"),
                                              merges=str(self.folder / "merges.txt"))
        self.model = RobertaForSequenceClassification(RobertaConfig.from_json_file(self.folder / "config.json"))
        result = self.model.load_state_dict(load_file(self.folder / "model.safetensors"), strict=False)
        if result.missing_keys:
            raise RuntimeError(f"model weights are missing: {result.missing_keys[:3]}")
        self.model.eval()

    @staticmethod
    def key(premise, hypothesis):
        return hashlib.sha1(f"{premise}\0{hypothesis}".encode()).hexdigest()[:20]

    def __call__(self, pairs, batch=16):
        todo = {self.key(*p): p for p in pairs if self.key(*p) not in self.cache}
        items = sorted(todo.items(), key=lambda kv: len(kv[1][0]) + len(kv[1][1]))
        if items and self.model is None:
            self._load()
        for s in range(0, len(items), batch):
            chunk = items[s:s + batch]
            enc = self.tokenizer([p for _, (p, _) in chunk], [h for _, (_, h) in chunk], padding=True,
                                 truncation="only_first", max_length=320, return_tensors="pt")
            with self.torch.inference_mode():
                probs = self.model(**enc).logits.softmax(-1).numpy()
            for (k, _), p in zip(chunk, probs):
                self.cache[k] = [round(float(x), 5) for x in p]
        if items and self.cache_path:
            self.cache_path.parent.mkdir(parents=True, exist_ok=True)
            self.cache_path.write_text(json.dumps(self.cache))
        return np.array([self.cache[self.key(*p)] for p in pairs])


def features(claim_scores):
    """Five numbers for one backstory from [(similarity, probabilities)] per claim."""
    con = [p[:, 0].max() for _, p in claim_scores]
    return [max(con), np.concatenate([p[:, 0] for _, p in claim_scores]).mean(),
            max(p[:, 2].max() for _, p in claim_scores),
            np.mean([np.mean(s) for s, _ in claim_scores]), len(claim_scores)]


def main():
    download(MODELS / "nli")
    checker, nli = Checker("data/novels"), NLI(cache="cache/nli_train.json")
    rows = []
    for r in pd.read_csv("data/train.csv").itertuples():
        search, scored = checker.retriever(r.book_name), []
        for claim in split_claims(r.content):
            hits = search.search(claim, aliases(r.char), 8)
            name = r.char.split("/")[0]
            probs = nli([(search.passages[i].text, f"{name}: {claim}") for i, _ in hits])
            scored.append((np.round([s for _, s in hits], 4), probs))
        rows.append([r.id, *np.round(features(scored), 5)])
    pd.DataFrame(rows, columns=["id", *FEATURES]).to_csv("results/nli_features.csv", index=False)


if __name__ == "__main__":
    main()
