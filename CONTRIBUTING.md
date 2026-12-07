# Contributing to Fear User Repository

Thank you for contributing to FUR. This guide explains how to prepare and submit a FearClient module.

## 1. Create a module

Start with the official [Fear Module Template](https://github.com/Fear-Selfbot/Fear-Module-Template):

1. Open the template repository.
2. Click **Use this template** to create your own module repository.
3. Clone your repository and install dependencies with [uv](https://docs.astral.sh/uv/).

The template includes the expected project structure, the Fear Module SDK dependency, a manifest, and an example command.

## 2. Module requirements

A publishable module must:

- Have a unique ID containing lowercase letters, digits, and single hyphens only (for example, `weather-tools`).
- Include a valid `fear-module.json` in the archive root.
- Include the Python entrypoint declared by `entrypoint` in the manifest.
- Include a `uv.lock` generated for the module's `pyproject.toml`.
- Declare a valid license and accurate FearClient compatibility requirements.
- Exclude virtual environments, caches, Git metadata, credentials, and local configuration.

### Manifest

The manifest is named `fear-module.json`. These fields are required:

| Field | Description |
| --- | --- |
| `id` | Unique module ID. Must match the registry key and archive directory. |
| `name` | Human-readable module name. |
| `version` | Release version in strict `MAJOR.MINOR.PATCH` format. |
| `author` | Module author or maintainer. |
| `description` | Short module description. |
| `entrypoint` | Relative path to the Python entrypoint. |
| `min_fear_version` | Minimum compatible FearClient version. |
| `license` | SPDX identifier or clear license name. |

Optional fields supported by the schema: `max_fear_version`, `homepage`, `repository`, and `keywords`.

The manifest must conform to [schemas/module.schema.json](schemas/module.schema.json). Unknown fields are not allowed.

### Dependencies

Manage dependencies with uv and keep `pyproject.toml` and `uv.lock` in sync:

```bash
uv lock
uv sync
```

If your code imports a package directly, declare it as a direct project dependency instead of relying on it being installed transitively.

Each FUR module uses its own dependency environment. Do not assume that another module's dependencies or packages installed globally in FearClient will be available.

## 3. Versioning

FUR uses strict `MAJOR.MINOR.PATCH` versions:

- **MAJOR:** incompatible changes.
- **MINOR:** backward-compatible functionality.
- **PATCH:** backward-compatible fixes.

The version in `fear-module.json` must match the release version and the version key in `registry.json`.

Published versions are immutable. Never replace an existing archive or change the contents associated with an already published version. Publish a new version for every change.

The `latest` field must point to an existing version in the module's `versions` object. Keep all previous versions in the registry.

## 4. Prepare the archive

Create a ZIP archive whose root contains the module files directly. Do not wrap the files in an extra enclosing project directory.

Example archive contents:

```text
fear-module.json
uv.lock
pyproject.toml
main.py
handlers/
├── __init__.py
└── weather.py
```

Before creating the archive:

1. Set the intended release version in `fear-module.json`.
2. Make sure `uv.lock` is up to date.
3. Test the module with the target FearClient version.
4. Exclude `.venv/`, `.git/`, `__pycache__/`, `.pyc` files, editor settings, credentials, and other local-only files.

Store the archive at:

```text
modules/<module-id>/<version>.zip
```

For example: `modules/weather-tools/1.2.0.zip`.

## 5. Calculate the SHA-256 checksum

Calculate the checksum from the final ZIP archive.

Linux:

```bash
sha256sum modules/weather-tools/1.2.0.zip
```

macOS:

```bash
shasum -a 256 modules/weather-tools/1.2.0.zip
```

PowerShell:

```powershell
(Get-FileHash .\modules\weather-tools\1.2.0.zip -Algorithm SHA256).Hash.ToLower()
```

Put the resulting 64-character lowercase hexadecimal digest in `registry.json`. If the archive changes, calculate the checksum again.

## 6. Update the registry

Add the new version to the module entry in `registry.json`.

Example:

```json
{
  "schema_version": 1,
  "modules": {
    "weather-tools": {
      "latest": "1.2.0",
      "versions": {
        "1.1.0": {
          "archive": "modules/weather-tools/1.1.0.zip",
          "sha256": "<sha256-of-1.1.0.zip>"
        },
        "1.2.0": {
          "archive": "modules/weather-tools/1.2.0.zip",
          "sha256": "<sha256-of-1.2.0.zip>"
        }
      }
    }
  }
}
```

When publishing an update:

- Add the new archive under `modules/<module-id>/<version>.zip`.
- Add its version entry and checksum to `registry.json`.
- Update `latest` to the new stable version.
- Keep all previously published version entries and archives unchanged.

The registry must conform to [schemas/registry.schema.json](schemas/registry.schema.json). The module ID, manifest version, registry key, archive path, and ZIP contents must agree.

## 7. Submit a Pull Request

1. Fork the FUR repository.
2. Create a branch for your contribution.
3. Add the versioned ZIP archive and update `registry.json`.
4. Check the JSON files and verify the archive checksum.
5. Open a Pull Request against the `main` branch.

Include the following in the Pull Request description:

- Module name and ID.
- Version being published.
- Short description and repository link.
- FearClient versions tested.
- Confirmation that the archive checksum matches the registry entry.

A maintainer will review the manifest, archive layout, registry changes, compatibility information, and submitted code. Be prepared to make changes if something does not meet the requirements.

## 8. Security

FUR distributes third-party Python code. A valid checksum confirms that an archive matches the registry; it does not prove that the code is safe.

Do not include secrets, tokens, personal data, or credentials. Avoid obfuscated code and unexplained network or filesystem behavior. Document external services and sensitive operations.

For vulnerability reports concerning FUR, follow [SECURITY.md](SECURITY.md).

---

By submitting a module, you confirm that you have the right to publish its contents under the license declared in its manifest.
