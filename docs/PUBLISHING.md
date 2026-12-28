# Publishing and validation

## The book on GitHub Pages

The Pages workflow builds the tracked `docs/` tree with Jekyll. It runs when a push to
`main` changes that tree and supports manual dispatch. For a source edit that affects a
generated view, run the relevant generator and include its output in the PR. For prose-only
edits, update the authored page directly. [Pages workflow](../.github/workflows/jekyll-gh-pages.yml).

Find the timeline, atlas, memory map and reference books through the [reader’s guide](README.md).

## Canon retrieval service

Story validation builds and smoke-tests the Vercel bundle on pushes and pull requests.
Production publishing uses the separate **Deploy canon service** workflow. Dispatch it on
`main` with owner authorization. That workflow checks the deployed index against the built
artifact. [Service setup and deployment](../services/api/README.md#deploying) ·
[Deploy workflow](../.github/workflows/deploy-canon-service.yml).

## Pull request checks

The required `validate` job is in **Validate Story World**. It runs story lint, kinship tests,
the export boundary and playability checks, and retrieval smoke tests. It also uploads a
generated timeline artifact. The separate **CI** workflow uses path filters, including
`database/**` and `DESIGN.md`, so its presence depends on the files changed.
[Story validation](../.github/workflows/story-validation.yml) · [CI](../.github/workflows/ci.yml).

For generator commands and the canon-to-game handoff, follow the
[authoring guide](../database/AUTHORING.md).
