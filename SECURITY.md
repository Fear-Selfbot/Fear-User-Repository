
# Contributing to Fear User Repository

Thank you for contributing to the Fear User Repository (FUR).

FUR is a community repository of modules for FearClient. All module
submissions are reviewed through Pull Requests.

## 1. Module Requirements

Every module must:

- Have a unique module ID.
- Include a valid `fear-module.json` manifest.
- Include a `requirements.lock` dependency lock file.
- Provide a valid Python entrypoint.
- Declare its FearClient compatibility range.
- Have a valid license.
- Pass all repository validation checks.

## 2. Module ID

Module IDs must:

- Contain only lowercase Latin letters, numbers, and hyphens.
- Start and end with a letter or number.
- Not contain consecutive or trailing hyphens.
- Be unique across the repository.
- Remain unchanged after publication.

Example: `example-module`

## 3. Versioning

FUR uses Semantic Versioning (SemVer):

`MAJOR.MINOR.PATCH`

Examples:

- `1.0.0` - Initial release.
- `1.1.0` - Backward-compatible functionality.
- `1.1.1` - Backward-compatible bug fixes.
- `2.0.0` - Breaking changes.

Rules:

- Published versions are immutable.
- Existing versions must never be overwritten.
- Every release must have a unique version.
- All published versions remain available.
- The `latest` field must reference an existing stable version.

## 4. Module Manifest

Every module must include `fear-module.json` in the root of its archive.

Required fields:

| Field | Description |
|---|---|
| `id` | Unique module identifier |
| `name` | Display name |
| `version` | Module version |
| `author` | Module author |
| `description` | Short module description |
| `entrypoint` | Python entrypoint relative to archive root |
| `min_fear_version` | Minimum supported FearClient version |
| `license` | Module license |

Optional fields:

- `max_fear_version`
- `homepage`
- `repository`
- `keywords`

The manifest must conform to `schemas/module.schema.json`.

## 5. Archive Structure

Each published version must be stored at:

`modules/{id}/{version}.zip`

Example:

```text
modules/
└── example-module/
    ├── 1.0.0.zip
    └── 1.1.0.zip
```

The archive must contain:

```text
example-module/
├── fear-module.json
├── requirements.lock
├── main.py
└── src/
    ├── handlers.py
    └── utils.py
```

The archive root must contain `fear-module.json`, `requirements.lock`,
and the declared entrypoint. The example above shows the archive contents,
not an additional enclosing directory.

The `entrypoint` path is relative to the archive root.

## 6. Dependencies

Dependencies must be declared in `requirements.lock`.

Rules:

- All dependencies must have pinned versions.
- Dependency hashes must be included.
- Dependencies are installed into an isolated environment for each module.
- Modules must not rely on undeclared dependencies.
- Do not include the Python standard library in the lock file.

## 7. FearClient Compatibility

Every module must declare:

- `min_fear_version`
- `max_fear_version` (optional)

A module must not claim compatibility with versions it has not been tested against.

The repository validator checks the declared compatibility metadata.

## 8. Pull Request Process

To publish a module:

1. Fork this repository.
2. Prepare your module and its manifest.
3. Build the ZIP archive.
4. Calculate its SHA-256 checksum.
5. Add the archive to `modules/{id}/{version}.zip`.
6. Update `registry.json`.
7. Submit a Pull Request.

Every submission must pass automated validation before it can be merged.

## 9. Security

Modules are third-party Python code and execute with the permissions
available to FearClient.

Review module source code before installation.

SHA-256 verifies archive integrity. It does not guarantee that a module
is trustworthy or safe.

Do not submit malware, credential stealers, destructive code, or modules
that violate the rights of others.

## 10. License

Authors are responsible for ensuring that their modules have a valid
license and that they have the right to distribute all included content.
