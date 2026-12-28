"""Find the passages most relevant to a claim: BM25 and embeddings, merged by rank."""
import math
import re
from collections import Counter, defaultdict

import numpy as np

WORD = re.compile(r"[a-zà-ÿ]+(?:-[a-zà-ÿ]+)*")


def tokens(text):
    return [w for w in WORD.findall(text.lower()) if len(w) > 2]


class BM25:
    def __init__(self, texts, k1=1.5, b=0.75):
        docs = [Counter(tokens(t)) for t in texts]
        length = np.array([sum(d.values()) for d in docs], float)
        self.norm = k1 * (1 - b + b * length / length.mean())
        self.k1, self.n, self.postings = k1, len(docs), defaultdict(list)
        for i, d in enumerate(docs):
            for w, c in d.items():
                self.postings[w].append((i, c))

    def scores(self, query):
        out = np.zeros(self.n)
        for w in set(tokens(query)):
            hits = self.postings.get(w, [])
            idf = math.log(1 + (self.n - len(hits) + 0.5) / (len(hits) + 0.5))
            for i, c in hits:
                out[i] += idf * c * (self.k1 + 1) / (c + self.norm[i])
        return out


class Retriever:
    """Searches in and around passages that name the character.

    Novels often name someone once and then say "he" for a page, so passages up to `near` steps from a
    mention count too."""

    def __init__(self, passages, embedder, vectors=None, near=5):
        self.passages, self.embedder, self.near = passages, embedder, near
        self.bm25 = BM25([p.text for p in passages])
        self.vectors = embedder([p.text for p in passages]) if vectors is None else vectors
        self.lower = [p.text.lower() for p in passages]

    def mentions(self, names):
        named = np.array([any(n in t for n in names) for t in self.lower])
        return np.convolve(named, np.ones(2 * self.near + 1), "full")[self.near:self.near + len(named)] > 0

    def search(self, claim, names, k=8):
        """Return [(passage index, cosine similarity)], best first."""
        allowed = self.mentions(names)
        if not allowed.any():
            allowed[:] = True
        query = f"{names[0]} {claim}"
        cosine = self.vectors @ self.embedder([query])[0]
        rank_sum = np.zeros(len(self.passages))
        for score in (self.bm25.scores(claim), cosine):  # reciprocal rank fusion
            order = np.argsort(-np.where(allowed, score, -np.inf), kind="stable")
            rank_sum[order] += 1 / (60 + np.arange(len(order)))
        rank_sum[~allowed] = -1
        picked = []
        for i in np.argsort(-rank_sum, kind="stable"):
            if not allowed[i] or len(picked) == k:
                break
            if all(abs(i - j) > 1 for j, _ in picked):  # neighbours overlap
                picked.append((int(i), float(cosine[i])))
        return picked
