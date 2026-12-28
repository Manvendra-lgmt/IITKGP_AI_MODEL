"""Backstory -> claims -> passages from the novel -> LLM judgement -> verdict."""
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from .evaluate import classifier, log_odds
from .models import Embedder
from .novel import aliases, load_passages, split_claims
from .retrieval import Retriever


@dataclass
class Result:
    claims: list
    evidence: list        # passages shown to the LLM, in story order
    raw: float            # the LLM's P(contradicts) after reading them
    probability: float    # after calibration on labelled cases

    @property
    def contradicts(self):
        return self.probability >= 0.5


class Checker:
    def __init__(self, novels_dir="data/novels", embedder=None, judge=None, per_claim=8, passages=8,
                 cache="cache"):
        self.novels_dir, self.cache = Path(novels_dir), Path(cache)
        self.embedder, self.judge = embedder, judge
        self.per_claim, self.passages = per_claim, passages
        self.retrievers, self.calibration = {}, None

    def retriever(self, book):
        """Index a novel once; its embeddings (about two minutes) are kept on disk."""
        if book not in self.retrievers:
            self.embedder = self.embedder or Embedder()
            passages = load_passages(self.novels_dir / f"{book}.txt")
            saved = self.cache / f"{book}.npy"
            vectors = np.load(saved) if saved.exists() else None
            if vectors is None or len(vectors) != len(passages):
                vectors = self.embedder([p.text for p in passages])
                self.cache.mkdir(parents=True, exist_ok=True)
                np.save(saved, vectors)
            self.retrievers[book] = Retriever(passages, self.embedder, vectors)
        return self.retrievers[book]

    def evidence(self, book, character, backstory):
        """The passages ranked best for any claim, put back into story order."""
        search, best = self.retriever(book), {}
        for claim in split_claims(backstory):
            for rank, (i, _) in enumerate(search.search(claim, aliases(character), self.per_claim)):
                best[i] = min(rank, best.get(i, rank))
        chosen = sorted(best, key=lambda i: (best[i], i))[:self.passages]
        return [search.passages[i] for i in sorted(chosen)]

    def calibrate(self, llm_scores, contradicts):
        """The LLM ranks cases better than it sets a cut-off, so learn the cut-off from labels."""
        self.calibration = classifier().fit(log_odds(llm_scores).reshape(-1, 1), contradicts)

    def check(self, book, character, backstory):
        if self.calibration is None:
            raise RuntimeError("call calibrate() first: raw LLM scores sit far below 0.5")
        passages = self.evidence(book, character, backstory)
        raw = self.judge.probability(book, character, backstory, passages)
        p = self.calibration.predict_proba(log_odds([[raw]]))[0, 1]
        return Result(split_claims(backstory), passages, raw, float(p))
