"""Warm the production embedder or verify retrieval from an assembled Vercel bundle."""

import argparse
import json
import math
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
    entity_id = client.get("/entities").json()["entities"][0]["id"]
    assert client.get(f"/entity/{entity_id}").json()["entity"]["id"] == entity_id
    response = client.get("/search", params={"q": "Harappa", "k": 1})
    response.raise_for_status()
    result = response.json()
    assert result["sources"] and result["sources"][0]["entity_id"] == "place_harappa", result
    print("Bundled canon retrieval passed", expected)
"""


def check_vercel_requirements(bundle: Path) -> None:
    """Check the deployment root consumed by Vercel, independent of the build environment."""
    lines = (bundle / "requirements.txt").read_text(encoding="utf-8").splitlines()
    entries = {line.strip() for line in lines}
    includes = ("-r", "--requirement", "-c", "--constraint")
    assert not any(line.startswith(includes) for line in entries), "Unresolved Vercel include"
    for pin in ("chromadb==1.5.9", "tokenizers==0.23.3"):
        assert pin in entries, f"Missing Vercel dependency: {pin}"
    print("Verified self-contained Vercel requirements")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path)
    bundle = parser.parse_args().bundle
    if bundle is not None:
        check_vercel_requirements(bundle)
        subprocess.run([sys.executable, "-c", CHECK_BUNDLE], cwd=bundle, check=True)
        return

    from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

    vectors = DefaultEmbeddingFunction()(["Harappa", "Harappa " * 512])
    assert len(vectors) == 2
    for vector in vectors:
        assert len(vector) == 384 and all(map(math.isfinite, vector)), "Invalid ONNX embedding"
    print("ONNX embedder initialized with 384 dimensions")


if __name__ == "__main__":
    main()
