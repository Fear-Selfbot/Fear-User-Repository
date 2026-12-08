# FUR Package Format

FUR distributes FearClient modules as immutable, versioned ZIP archives. The registry is the index; each release archive contains the module source and its locked dependencies.

## Repository Layout

```text
registry.json
schemas/
  registry.schema.json
  module.schema.json
modules/
  <module-id>/
    <version>.zip
```

## Module Archive Layout

The ZIP root must contain the module files directly. Do not add an enclosing project directory.

```text
fear-module.json
pyproject.toml
uv.lock
main.py
handlers/
  __init__.py
  example.py
```

Required root files:

- `fear-module.json`: module metadata.
- `uv.lock`: resolved dependency versions.
- `pyproject.toml`: project metadata and direct dependencies.
- The Python file declared by the manifest's `entrypoint`.

## Manifest

File: `fear-module.json`

```json
{
  "id": "example-module",
  "name": "Example Module",
  "version": "1.0.0",
  "author": "Developer",
  "description": "An example FearClient module.",
  "entrypoint": "main.py",
  "min_fear_version": "0.1.0",
  "license": "MIT",
  "keywords": ["example"]
}
```

Required fields:

| Field | Rules |
| --- | --- |
| `id` | 1-64 chars; lowercase letters/digits separated by single hyphens |
| `name` | 1-100 chars |
| `version` | Strict `MAJOR.MINOR.PATCH` |
| `author` | 1-100 chars |
| `description` | 1-500 chars |
| `entrypoint` | Safe relative path to a Python file |
| `min_fear_version` | Strict `MAJOR.MINOR.PATCH` |
| `license` | 1-64 chars |

Optional fields: `max_fear_version`, `homepage`, `repository`, and `keywords` (up to 20 unique strings, each 1-32 chars). Unknown fields are rejected. See `schemas/module.schema.json` for the exact contract.

## Registry

File: `registry.json`

```json
{
  "schema_version": 1,
  "modules": {
    "example-module": {
      "latest": "1.0.0",
      "versions": {
        "1.0.0": {
          "archive": "modules/example-module/1.0.0.zip",
          "sha256": "<64-character-lowercase-sha256>"
        }
      }
    }
  }
}
```

Rules:

- `schema_version` is currently `1`.
- The module key must match the manifest ID.
- Every version key uses strict `MAJOR.MINOR.PATCH`.
- `latest` must reference a version present in `versions`.
- Archive paths must be `modules/<module-id>/<version>.zip`.
- Each version entry requires the archive path and 64-character lowercase SHA-256.
- Keep all previously published versions in the registry.

## Integrity and Safety

FearClient verifies the registry checksum before installing a FUR archive. It also validates archive paths, file types, manifest metadata, and entrypoint before activation.

A checksum proves archive integrity, not that its code is trustworthy. Modules execute Python code inside the FearClient process. Review source code and dependencies before installing.

Never publish credentials, tokens, personal data, virtual environments, caches, Git metadata, or local configuration.