# Chroma Service

Builds and persists a Chroma vector index over **canonical** SouthOfTethys lore.

## Source of truth

The indexer reads the `DB_FOLDERS` allowlist in
[index_chroma_service.py](index_chroma_service.py), including historical records, ecology,
places and field-diary records. Optional source snippets live under `snippets/inbox/`.

The [metadata schema guide](schemas/README.md) covers metadata validation. Use the
[Canon API guide](../api/README.md) for the retrieval demo and hosted service.

## Run

Run Compose from the repository root. Both images use that build context so pip can
read the shared ChromaDB and Tokenizers pins in `services/api/embedding-requirements.txt`.
To build only the indexer, run `docker build -f services/chroma/Dockerfile .`.

```bash
docker compose -f docker-compose.chroma.yml up --build
```

Env:

| Variable | Default | Role |
|----------|---------|------|
| `REPO_DIR` | `/app/repo` | Repo mount |
| `CHROMA_PERSIST_DIR` | `/data/chroma` | Local store |
| `EMBEDDING_MODEL` | `all-MiniLM-L6-v2` | Embeddings |
| `CHROMA_CLOUD_API_KEY` | — | Use Chroma Cloud |
| `CHROMA_TENANT` | — | Cloud tenant |
| `CHROMA_DATABASE` | — | Cloud DB |
| `INSERT_VALIDATE` | — | Validate metadata before insert |

## Incremental upsert

```bash
python scripts/index_changes.py --files database/characters/character_kavik.json
python scripts/index_changes.py --git-range HEAD~1..HEAD
```

Collection name: `southoftethys`.

Back up `/data/chroma` regularly; the index is not committed to git.
