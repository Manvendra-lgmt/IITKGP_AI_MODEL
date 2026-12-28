"""The sentence embedder. Runs locally on a CPU; no API key is used."""
import os
from pathlib import Path

import numpy as np

MODELS = Path(os.environ.get("BACKSTORY_MODELS", "models"))
LLM_FILE = "gemma4-12b-q4_k_m.gguf"


class Embedder:
    """all-MiniLM-L6-v2 sentence embeddings (ONNX)."""

    def __init__(self, folder=None):
        import onnxruntime
        from tokenizers import Tokenizer
        folder = Path(folder or MODELS / "emb" / "onnx")
        self.tokenizer = Tokenizer.from_file(str(folder / "tokenizer.json"))
        self.tokenizer.enable_truncation(256)
        self.tokenizer.enable_padding()
        self.session = onnxruntime.InferenceSession(str(folder / "model.onnx"),
                                                    providers=["CPUExecutionProvider"])

    def __call__(self, texts, batch=64):
        order = np.argsort([len(t) for t in texts], kind="stable")
        out = np.zeros((len(texts), 384), np.float32)
        for s in range(0, len(texts), batch):
            idx = order[s:s + batch]
            enc = self.tokenizer.encode_batch([texts[i] for i in idx])
            ids = np.array([e.ids for e in enc], np.int64)
            mask = np.array([e.attention_mask for e in enc], np.int64)
            hidden = self.session.run(None, {"input_ids": ids, "attention_mask": mask,
                                             "token_type_ids": np.zeros_like(ids)})[0]
            mean = (hidden * mask[..., None]).sum(1) / mask.sum(1, keepdims=True)
            out[idx] = mean / np.linalg.norm(mean, axis=1, keepdims=True)
        return out
