"""A local open LLM (Gemma 4 12B, 4-bit) reads the evidence and judges the backstory."""
import hashlib
import json
from pathlib import Path

import numpy as np

from .models import LLM_FILE, MODELS

RULES = """You check whether an invented backstory for a character can be true in the world of a novel.
The backstory is new, so most of its details will not appear in the novel. That is normal and is not a contradiction.
It CONTRADICTS the novel only if some detail cannot be true together with what the novel establishes, for example:
- dates, ages, places or the order of events that clash with the novel's timeline;
- meeting or knowing someone earlier than, or differently from, how the novel has it;
- loyalties, motives, family or abilities that the novel shows to be otherwise;
- a cause or outcome of an event that differs from the one the novel gives."""


ASK = "<turn|>\n<|turn>model\n<|channel>thought\n<channel|>"


def prompt(book, character, backstory, passages):
    """Gemma 4's chat format. `ASK` ends the turn with its thinking step switched off."""
    evidence = "\n\n".join(f"[{n}] (chapter {p.chapter}) {p.text}" for n, p in enumerate(passages, 1))
    evidence = f"Passages from the novel, in story order:\n\n{evidence}\n\n" if passages else ""
    return (f"<bos><|turn>system\n{RULES}<turn|>\n<|turn>user\nNovel: {book}\nCharacter: {character}\n\n"
            f"{evidence}Backstory to check:\n{backstory}\n\n")


class Judge:
    def __init__(self, path=None, cache=None, threads=4):
        self.path = Path(path or MODELS / "llm" / LLM_FILE)
        self.cache_path = Path(cache) if cache else None
        self.cache = {}
        if self.cache_path and self.cache_path.exists():
            self.cache = json.loads(self.cache_path.read_text())
        self.threads, self.llm = threads, None

    def _cached(self, text, compute):
        key = hashlib.sha1(text.encode()).hexdigest()[:20]
        if key not in self.cache:
            if self.llm is None:
                from llama_cpp import Llama
                self.llm = Llama(str(self.path), n_ctx=4096, n_batch=512, n_threads=self.threads,
                                 seed=0, verbose=False)
            self.cache[key] = compute(text)
            if self.cache_path:
                self.cache_path.parent.mkdir(parents=True, exist_ok=True)
                self.cache_path.write_text(json.dumps(self.cache))
        return self.cache[key]

    def _yes(self, text):
        import llama_cpp
        ids = self.llm.tokenize(text.encode(), add_bos=False, special=True)
        self.llm.reset()
        self.llm.eval(ids)
        logits = llama_cpp.llama_get_logits_ith(self.llm.ctx, -1)
        yes, no = (logits[self.llm.tokenize(w, add_bos=False)[0]] for w in (b"Yes", b"No"))
        return float(f"{1 / (1 + np.exp(np.float64(no) - yes)):.6g}")  # six figures: tiny odds still rank

    def probability(self, *case):
        """P(the backstory contradicts the novel), read from the model's Yes/No odds."""
        return self._cached(prompt(*case) + "Does the backstory contradict the novel? Answer Yes or No."
                            + ASK, self._yes)

    def reason(self, contradicts, *case):
        """A short written explanation of a verdict, citing passages by number."""
        def write(text):
            ids = self.llm.tokenize(text.encode(), add_bos=False, special=True)
            out = self.llm.create_completion(ids, max_tokens=160, temperature=0, stop=["<turn|>"])
            return out["choices"][0]["text"].strip()
        verdict = "contradicts" if contradicts else "is consistent with"
        return self._cached(prompt(*case) + f"The backstory {verdict} the novel. In at most three sentences, say "
                            "why, citing passage numbers. Use only the passages; if they do not settle a point, "
                            "say so." + ASK, write)
