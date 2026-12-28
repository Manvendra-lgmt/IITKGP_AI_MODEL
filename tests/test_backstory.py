"""Fast tests: small fake models, no downloads and no hackathon data."""
import pickle

import numpy as np
import pytest

from experiments.nli_baseline import TensorsOnly
from backstory.evaluate import metrics
from backstory.judge import prompt
from backstory.pipeline import Checker
from backstory.novel import Passage, aliases, load_passages, split_claims, split_sentences
from backstory.retrieval import BM25, Retriever


def fake_embedder(texts):
    """Bag-of-letters vectors: deterministic, and similar texts score higher."""
    v = np.array([[t.lower().count(c) + 0.01 for c in "abcdefghijklmnopqrstuvwxyz"] for t in texts])
    return v / np.linalg.norm(v, axis=1, keepdims=True)


@pytest.fixture
def novel(tmp_path):
    filler = "The sea was calm and the crew slept well that night. " * 25
    text = ("Header\n*** START OF THE PROJECT GUTENBERG EBOOK 1 ***\nCHAPTER I. One\nCHAPTER II. Two\n\n"
            f"CHAPTER I.\n{filler}Faria was arrested in 1811 at Milan.\n"
            f"CHAPTER II.\n{filler}Noirtier could only move his eyes.\n*** END OF THE BOOK ***\nLICENSE TEXT")
    path = tmp_path / "Book.txt"
    path.write_text(text, encoding="utf-8")
    return path


def test_passages_skip_contents_and_licence(novel):
    p = load_passages(novel)
    assert {x.chapter for x in p} == {1, 2}
    assert not any("LICENSE" in x.text or "Header" in x.text for x in p)


def test_passages_do_not_cross_chapters(novel):
    assert not any("Faria" in x.text and "Noirtier" in x.text for x in load_passages(novel))


def test_every_sentence_is_kept(novel):
    text = " ".join(x.text for x in load_passages(novel))
    assert "arrested in 1811" in text and "move his eyes" in text


def test_titles_do_not_end_sentences():
    assert len(split_sentences("M. Noirtier spoke. He left.")) == 2


def test_claims_split_and_keep_all_words():
    text = "**Rift**: He fled in 1804; his son stayed behind in Paris; alone. He returned at last to Rome."
    claims = split_claims(text)
    assert len(claims) == 3
    assert claims[1].endswith("alone.")
    assert all(w in " ".join(claims) for w in ("1804", "Paris", "Rome"))


def test_unknown_character_uses_own_name():
    assert aliases("Jane Doe/JD") == ["jane doe", "jd"]


def test_bm25_prefers_the_matching_text():
    s = BM25(["a red horse ran", "blue sky above", "the horse and the horse slept"]).scores("horse")
    assert s[1] == 0 and s[2] > s[0] > 0


def test_retrieval_stays_on_the_character():
    ps = [Passage(1, 0, t) for t in ("Faria hid treasure maps.", "x", "Noirtier hid treasure maps.", "y",
                                     "Faria slept.")]
    hits = [i for i, _ in Retriever(ps, fake_embedder, near=0).search("hid treasure maps", ["faria"], 5)]
    assert hits[0] == 0 and set(hits) == {0, 4}


def test_retrieval_reaches_passages_that_only_say_he():
    ps = [Passage(1, 0, t) for t in ("Faria woke.", "x", "He was jailed in 1811.", "y", "He was jailed.")]
    hits = {i for i, _ in Retriever(ps, fake_embedder, near=2).search("jailed in 1811", ["faria"], 5)}
    assert hits == {0, 2}


def test_retrieval_falls_back_when_character_is_absent():
    ps = [Passage(1, 0, "The horse ran."), Passage(1, 0, "x"), Passage(1, 0, "Rain fell.")]
    assert Retriever(ps, fake_embedder).search("horse", ["nobody"], 1)[0][0] == 0


def test_prompt_contains_evidence_only_when_given():
    p = Passage(3, 0, "He was jailed in 1811.")
    assert "[1] (chapter 3) He was jailed" in prompt("B", "C", "story", [p])
    assert "Passages" not in prompt("B", "C", "story", [])


def test_checkpoint_loader_refuses_code():
    class Evil:
        def __reduce__(self):
            return (print, ("ran",))
    import io
    with pytest.raises(pickle.UnpicklingError):
        TensorsOnly(io.BytesIO(pickle.dumps(Evil()))).load()


def test_metrics_on_known_answers():
    y = np.array([0, 0, 1, 1] * 5)
    good = metrics(y, y[:, None].astype(float))
    flat = metrics(y, np.zeros((20, 1)))
    assert good["accuracy"] == good["auc"] == 1 and flat["balanced_accuracy"] == 0.5


class FakeJudge:
    """Says a backstory contradicts if it has a year the passages lack."""

    def probability(self, book, character, backstory, passages):
        shown = " ".join(p.text for p in passages)
        return 0.2 if "1815" in backstory and "1815" not in shown else 0.01


def test_whole_pipeline_flags_the_wrong_year(novel, tmp_path):
    checker = Checker(novel.parent, fake_embedder, FakeJudge(), cache=tmp_path / "cache")
    with pytest.raises(RuntimeError):
        checker.check("Book", "Faria", "He was arrested in 1815.")
    checker.calibrate([0.2, 0.3, 0.01, 0.02] * 5, [1, 1, 0, 0] * 5)
    bad = checker.check("Book", "Faria", "He was arrested in 1815.")
    good = checker.check("Book", "Faria", "He was arrested in 1811.")
    assert bad.contradicts and not good.contradicts
    assert any("1811" in p.text for p in bad.evidence)
    assert (tmp_path / "cache" / "Book.npy").exists()
