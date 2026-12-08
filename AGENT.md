# Agent Guide

Read [Package Format](docs/package-format.md) before changing manifests, archives, schemas, or registry entries. Read [Publishing](docs/publishing.md) before preparing a release.

## Rules

- Treat `registry.json`, schemas, and published ZIP archives as one consistent package index.
- Keep `schema_version` at the supported value unless implementing a deliberate migration.
- Module IDs use lowercase letters/digits separated by single hyphens. Versions use strict `MAJOR.MINOR.PATCH`.
- Published versions are immutable. Never replace an existing release archive or rewrite its checksum.
- Every release archive must include root-level `fear-module.json`, `uv.lock`, and the manifest entrypoint.
- Recalculate SHA-256 from the final ZIP. Never guess or copy a digest from another build.
- Preserve archive path checks, manifest/registry consistency checks, and CI validation.
- Do not add unreviewed binaries, secrets, credentials, local environments, or generated junk.

## Validation

```bash
uv sync
uv run python scripts/validate.py
``

The GitHub Actions workflow runs the validator on Pull Requests and pushes to `main`. Do not claim validation passed unless it was run.