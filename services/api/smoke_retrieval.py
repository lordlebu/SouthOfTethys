"""Warm the production embedder or verify retrieval from an assembled Vercel bundle."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

CHECK_BUNDLE = """
import json
from pathlib import Path

from app import app
from fastapi.testclient import TestClient

with TestClient(app) as client:
    expected = json.loads(Path("index-health.json").read_text(encoding="utf-8"))
    response = client.get("/health")
    response.raise_for_status()
    health = response.json()
    assert health["chroma"] and expected["indexed_chunks"] > 0, health
    assert all(health.get(key) == value for key, value in expected.items()), health
    response = client.get("/search", params={"q": "Harappa", "k": 1})
    response.raise_for_status()
    result = response.json()
    assert result["sources"] and result["sources"][0]["entity_id"], result
    print("Bundled canon retrieval passed", expected)
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path)
    bundle = parser.parse_args().bundle
    if bundle is not None:
        subprocess.run([sys.executable, "-c", CHECK_BUNDLE], cwd=bundle, check=True)
        return

    from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

    vectors = DefaultEmbeddingFunction()(["Harappa"])
    assert len(vectors) == 1 and len(vectors[0]) == 384, "Unexpected ONNX embedding shape"
    print("ONNX embedder initialized with 384 dimensions")


if __name__ == "__main__":
    main()
