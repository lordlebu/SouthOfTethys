"""Assemble a deployable bundle of the canon API from this repo.

A Space is its own git repo and wants two things at its root that this repo cannot give it:
a `Dockerfile`, and a `README.md` whose YAML frontmatter configures the Space. This repo's
README is the lore one and must not be overwritten, so rather than pushing this repository
to a Space, this builds a small directory containing only what the service reads at runtime.

That also keeps the token surface small: the Space contains no `.env`, no notebooks, no
model weights, and none of the tooling -- just the API, the retrieval module it imports,
canon, and the prebuilt index.

    python services/api/build_space.py

The index is built into the bundle, not copied from the working directory -- Chroma leaves a
dead HNSW segment behind on every rebuild, and a copy would ship whatever state the developer
happened to leave behind rather than an index that matches this bundle's canon.

Then push `dist-space/` to the Space's git remote. Secrets are set in the Space UI and never
committed.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
EMBEDDING_REQUIREMENTS = Path(__file__).with_name("embedding-requirements.txt")

# Frontmatter is what makes it a Space rather than a plain repo. `app_port` must match the
# port the Dockerfile's CMD binds, or the Space builds and then serves nothing.
README = """---
title: South of Tethys Canon API
emoji: 🌊
colorFrom: green
colorTo: blue
sdk: docker
app_port: 7860
pinned: false
short_description: Retrieval over the Jambhudweepa canon, for the South of Tethys game
---

# South of Tethys — canon API

Retrieval over the canonical entities of Jambhudweepa, and grounded journal passages written
from what it retrieves. The game at [lordlebu.github.io/4000BCESaraswathy](https://lordlebu.github.io/4000BCESaraswathy/)
calls this to ask what canon knows about the tile the player is standing on.

| endpoint | cost | access |
|---|---|---|
| `GET /health` | none | public |
| `POST /lore` | none — local retrieval | public |
| `POST /ask` | inference provider | requires `X-Canon-Key` |

`/ask` is gated because it spends the owner's inference quota per call, and CORS does not
prevent that — it is a browser policy and command-line clients ignore it. With generation
configured and no key set the endpoint refuses rather than serving an open billable route.

The index is baked into the image, so canon changes reach this Space only through a rebuild.

Built from [lordlebu/SouthOfTethys](https://github.com/lordlebu/SouthOfTethys) —
`python services/api/build_space.py`.
"""

VERCEL_ENTRYPOINT = """# Vercel entrypoint. It looks for a top-level `app` in app.py.
#
# The service itself lives in services/api/main.py; this only re-exports it so the layout
# matches what the Space build and a local uvicorn run both use.
from services.api.main import app  # noqa: F401
"""

# maxDuration covers /ask: generation is seconds, and a cold start pays for the ONNX model
# load on top. Retrieval never comes close.
VERCEL_JSON = """{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "functions": {
    "app.py": {
      "maxDuration": 60,
      "excludeFiles": "{**/__pycache__/**,**/*.pyc,**/.env*}"
    }
  }
}
"""

# Only what main.py touches at runtime.
COPY = [
    ("services/api/main.py", "services/api/main.py"),
    ("services/api/portal.html", "services/api/portal.html"),
    ("services/api/requirements.txt", "services/api/requirements.txt"),
    ("services/api/embedding-requirements.txt", "services/api/embedding-requirements.txt"),
    ("services/api/Dockerfile", "Dockerfile"),
    ("vidur_portal/snippet_processor.py", "vidur_portal/snippet_processor.py"),
    ("database", "database"),
]

# Belt and braces: never let a secret into the assembled directory, whatever else changes.
NEVER = {".env", ".env.local", ".env.production", "hf_token.txt", "secrets.json"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", choices=("vercel", "space"), default="vercel")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    for line in EMBEDDING_REQUIREMENTS.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        package, expected = line.split("==")
        try:
            installed = version(package)
        except PackageNotFoundError:
            installed = "missing"
        if installed != expected:
            ap.error(f"{package} is {installed}, expected {expected}. Install services/api/requirements.txt.")

    out = args.out or (REPO / f"dist-{args.target}")
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    for src_rel, dst_rel in COPY:
        src, dst = REPO / src_rel, out / dst_rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", *NEVER))
        else:
            shutil.copy2(src, dst)

    # Build the index into the bundle rather than copying the working one.
    #
    # Chroma leaves the old HNSW segment behind every time a collection is deleted and
    # rebuilt, so a long-lived working directory accumulates them: this repo's had five
    # segment dirs for one live collection, four of them dead. Copying it would ship that.
    # A fresh directory also guarantees the index matches the canon in this bundle, rather
    # than whenever the developer last happened to reindex.
    print("indexing canon into the bundle ...", flush=True)
    env = {**os.environ, "REPO_DIR": str(out), "CHROMA_PERSIST_DIR": str(out / "storage" / "chroma"),
           "EMBEDDING_BACKEND": "onnx"}
    # A deploy bundle must always contain its own local index.
    env.pop("CHROMA_CLOUD_API_KEY", None)
    result = subprocess.run(
        [sys.executable, str(REPO / "services" / "chroma" / "index_chroma_service.py")],
        env=env, capture_output=True, text=True,
    )
    if result.returncode != 0:
        print("ERROR: indexing failed:")
        print(result.stdout[-2000:] or result.stderr[-2000:])
        return 1
    print("  " + (result.stdout.strip().splitlines() or ["indexed"])[-1])

    # Ship the ONNX embedding model.
    #
    # Chroma hardcodes its model cache to Path.home()/".cache" and downloads 86MB there on
    # first use. Serverless HOME is not writable, so that download fails and every retrieval
    # 500s -- the first Vercel deployment did precisely that. Chroma skips the fetch when the
    # extracted files are already present, so they travel with the bundle. The 79MB tarball
    # beside them in the local cache is not needed and is left behind.
    cache = Path.home() / ".cache" / "chroma" / "onnx_models" / "all-MiniLM-L6-v2" / "onnx"
    if not cache.exists():
        print("ERROR: no local ONNX model to bundle. Warm the cache once:")
        print("  python -c \"from chromadb.utils.embedding_functions import DefaultEmbeddingFunction as D; D()(['warm'])\"")
        return 1
    model_dst = out / "models" / "onnx_models" / "all-MiniLM-L6-v2" / "onnx"
    shutil.copytree(cache, model_dst)
    mb = sum(f.stat().st_size for f in model_dst.rglob("*") if f.is_file()) / 1048576
    print(f"  bundled the ONNX embedder ({mb:.0f} MB) -- no download at cold start")

    if args.target == "space":
        (out / "README.md").write_text(README, encoding="utf-8", newline="\n")
    else:
        # Vercel loads a top-level `app` from app.py and reads requirements.txt from the
        # project root, not a subdirectory. The Dockerfile is Spaces-only.
        (out / "app.py").write_text(VERCEL_ENTRYPOINT, encoding="utf-8", newline="\n")
        # Vercel's requirements parser rejects pip includes. Inline the shared pins here only.
        requirements = (out / "services/api/requirements.txt").read_text(encoding="utf-8")
        pins = EMBEDDING_REQUIREMENTS.read_text(encoding="utf-8").rstrip()
        (out / "requirements.txt").write_text(
            requirements.replace(f"-r {EMBEDDING_REQUIREMENTS.name}", pins),
            encoding="utf-8", newline="\n",
        )
        (out / "vercel.json").write_text(VERCEL_JSON, encoding="utf-8", newline="\n")
        (out / "Dockerfile").unlink(missing_ok=True)

    # The bundle builds from its own root, so nothing above it is available.
    (out / ".gitignore").write_text("__pycache__/\n*.pyc\n.env\n.env.*\n", encoding="utf-8", newline="\n")

    leaked = [p for p in out.rglob("*") if p.name in NEVER]
    if leaked:
        print("ERROR: refusing to leave secrets in the build:", [str(p) for p in leaked])
        return 1

    import chromadb

    collection = chromadb.PersistentClient(path=str(out / "storage" / "chroma")).get_collection(
        "southoftethys"
    )
    chunks = collection.count()
    revision = (collection.metadata or {}).get("canon_revision")
    index = json.loads((out / "database/index.json").read_text(encoding="utf-8"))
    if not chunks or chunks < sum(index["counts"].values()) or not revision:
        print("ERROR: the built index has insufficient coverage or no canon revision")
        return 1
    # Vercel receives a file upload, so identify the checkout in the index itself.
    source_sha = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO, text=True
    ).strip()
    collection.modify(metadata={**collection.metadata, "source_sha": source_sha})
    expected = {"source_sha": source_sha, "canon_revision": revision, "indexed_chunks": chunks}
    (out / "index-health.json").write_text(
        json.dumps(expected) + "\n", encoding="utf-8"
    )
    files = [p for p in out.rglob("*") if p.is_file()]
    size = sum(p.stat().st_size for p in files) / 1048576

    print(f"assembled {out.relative_to(REPO) if out.is_relative_to(REPO) else out}")
    print(f"  {len(files)} files, {size:.1f} MB, {chunks} indexed chunks")
    print()
    if args.target == "vercel":
        print("deploy it:")
        print(f"  cd {out}")
        print("  npx vercel deploy --prod")
        print()
        print("environment variables to set on the project (never as VITE_*):")
        print("  HF_TOKEN, CANON_API_KEY, CANON_LLM, CANON_ALLOWED_ORIGINS")
    else:
        print("push it:")
        print(f"  cd {out}")
        print("  git init && git add -A && git commit -m 'Canon API'")
        print("  git remote add space https://huggingface.co/spaces/<you>/<space>")
        print("  git push space main --force")
        print()
        print("then in the Space settings — Secrets: HF_TOKEN, CANON_API_KEY;")
        print("Variables: CANON_LLM, CANON_ALLOWED_ORIGINS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
