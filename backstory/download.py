"""Fetch the two pretrained models (7.2 GB) from their publishers.  python -m backstory.download"""
import hashlib
import json
import tarfile
import urllib.request

from .models import LLM_FILE, MODELS

EMBEDDER = ("https://chroma-onnx-models.s3.amazonaws.com/all-MiniLM-L6-v2/onnx.tar.gz",
            "913d7300ceae3b2dbc2c50d1de4baacab4be7b9380491c27fab7418616a16ec3")
# Docker's official copy of Gemma 4 12B (Apache 2.0), tag 12b-q4_K_M. Pulling is free and anonymous.
LLM_SHA256 = "0a270ec9fe6b34f4a0d33992b6135117b484ebc4766ab76b51d4ae8c457e4c42"
LLM_URL = "https://registry-1.docker.io/v2/ai/gemma4/blobs/sha256:" + LLM_SHA256
TOKEN_URL = "https://auth.docker.io/token?service=registry.docker.io&scope=repository:ai/gemma4:pull"


def fetch(url, path, sha256, headers=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        print("downloading", url, flush=True)
        part = path.with_name(path.name + ".part")
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers or {})) as r, open(part, "wb") as f:
            while block := r.read(1 << 20):
                f.write(block)
        part.rename(path)
    with open(path, "rb") as f:
        found = hashlib.file_digest(f, "sha256").hexdigest()
    if found != sha256:
        raise RuntimeError(f"{path} has hash {found}, expected {sha256}; delete it and try again")


def main():
    archive = MODELS / "emb" / "onnx.tar.gz"
    fetch(EMBEDDER[0], archive, EMBEDDER[1])
    if not (MODELS / "emb" / "onnx" / "model.onnx").exists():
        with tarfile.open(archive) as t:
            t.extractall(MODELS / "emb", filter="data")
    with urllib.request.urlopen(TOKEN_URL) as r:
        token = json.load(r)["token"]
    fetch(LLM_URL, MODELS / "llm" / LLM_FILE, LLM_SHA256,
          {"Authorization": f"Bearer {token}"})
    print("models ready in", MODELS)


if __name__ == "__main__":
    main()
