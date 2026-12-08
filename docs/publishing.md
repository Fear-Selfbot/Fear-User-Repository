# Publishing to FUR

Use the official [Fear Module Template](https://github.com/Fear-Selfbot/Fear-Module-Template) to create and build a module. This guide describes the repository-side release process.

## 1. Prepare a Release

1. Implement and test the module against the intended FearClient version.
2. Update `version` in `fear-module.json`.
3. Ensure `pyproject.toml` and `uv.lock` are synchronized.
4. Build the archive from the module project root:

```bash
uv sync
uv run scripts/build.py
```

The template build script validates required metadata/files, checks the lockfile, tests locked production dependency installation in a temporary environment, creates the ZIP, and prints SHA-256. Default output: `dist/<module-id>/<version>.zip`.

Do not manually modify the ZIP after calculating its checksum.

## 2. Add the Archive

Copy the finished archive to:

```text
modules/<module-id>/<version>.zip
```

The archive root must contain the manifest and lockfile directly. Do not wrap the contents in an extra directory.

## 3. Update registry.json

Add a version entry under the existing module ID:

```json
{
  "latest": "1.2.0",
  "versions": {
    "1.1.0": {
      "archive": "modules/example-module/1.1.0.zip",
      "sha256": "<existing-release-sha256>"
    },
    "1.2.0": {
      "archive": "modules/example-module/1.2.0.zip",
      "sha256": "<sha256-printed-by-build>"
    }
  }
}
```

Preserve existing release entries. Change `latest` only when the new version is the latest stable release. Never overwrite a published archive or reuse a version number.

## 4. Validate Locally

From the FUR repository root:

```bash
uv sync
uv run python scripts/validate.py
```

The validator checks registry and manifest schemas, archive existence, SHA-256, ZIP paths and duplicate entries, required root files, manifest ID/version, and entrypoint presence.

## 5. Open a Pull Request

1. Fork this repository and create a feature branch.
2. Commit the new versioned ZIP and `registry.json` change.
3. Push the branch and open a Pull Request against `main`.
4. Include module ID/name, version, source repository, tested FearClient version(s), and build checksum in the PR description.

GitHub Actions runs `scripts/validate.py` for Pull Requests and pushes to `main`. Passing automated validation does not replace maintainer review.

## Release Checklist

- [ ] Manifest ID matches the registry key and archive directory.
- [ ] Manifest version matches the ZIP filename and registry version key.
- [ ] `uv.lock` matches `pyproject.toml`.
- [ ] ZIP contains `fear-module.json`, `uv.lock`, and the entrypoint at its root-relative path.
- [ ] ZIP excludes secrets, credentials, local environments, caches, and Git metadata.
- [ ] Registry checksum was calculated from the final archive.
- [ ] Existing published versions remain unchanged.
- [ ] Local validator passes.