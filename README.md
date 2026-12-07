# Fear User Repository (FUR)

**The community module repository for FearClient.**

FUR is a centralized repository for discovering, distributing, and installing community-created FearClient modules.

It provides a standardized package format, version history, integrity verification, and a Pull Request-based publishing process.

## Features

- **Community-driven:** Anyone can contribute modules through Pull Requests.
- **Versioned releases:** All published versions remain available.
- **Integrity verification:** Every archive is verified using SHA-256.
- **Isolated dependencies:** Each module has its own dependency environment.
- **Compatibility metadata:** Modules declare their supported FearClient versions.
- **Open source:** Module source code and metadata are available for review.

## Creating a Module

New modules should be created from the official [Fear Module Template](https://github.com/Fear-Selfbot/Fear-Module-Template).

Click **Use this template** on GitHub to create your own module repository. The template includes the SDK dependency, module manifest, example command, and project structure.

Once your module is ready, follow the publishing instructions in [CONTRIBUTING.md](CONTRIBUTING.md) to submit it to FUR.

## Repository Structure

```text
Fear-User-Repository/
├── schemas/
│   ├── registry.schema.json
│   └── module.schema.json
├── modules/
│   └── example-module/
│       └── 1.0.0.zip
├── scripts/
├── .github/
├── registry.json
├── README.md
├── README_RU.md
├── CONTRIBUTING.md
└── SECURITY.md
```

## Module Format

Every module archive must contain a `fear-module.json` manifest, a `uv.lock` dependency lock file, and its declared entrypoint.

Example:

```text
example-module/
├── fear-module.json
├── uv.lock
├── main.py
└── handlers/
    └── example.py
```

### Manifest

```json
{
  "id": "example-module",
  "name": "Example Module",
  "version": "1.0.0",
  "author": "Developer",
  "description": "An example FearClient module.",
  "entrypoint": "main.py",
  "min_fear_version": "1.0.0",
  "license": "MIT"
}
```

## Versioning

FUR follows Semantic Versioning (SemVer):

`MAJOR.MINOR.PATCH`

All published versions are retained in the registry. Existing releases are immutable.

## Package Integrity

Every package is distributed as a ZIP archive.

The registry stores the SHA-256 checksum of each archive. FearClient verifies the checksum before installation.

## Dependencies

Each module uses an isolated dependency directory.

This prevents dependency conflicts between modules and avoids modifying the global FearClient environment.

Dependencies are managed and locked with uv. The `uv.lock` file records the resolved dependency versions.

## Publishing Modules

Contributions are accepted through Pull Requests.

To publish a module:

1. Create your module using the [Fear Module Template](https://github.com/Fear-Selfbot/Fear-Module-Template).
2. Prepare your module and its manifest.
3. Build the ZIP archive.
4. Calculate its SHA-256 checksum.
5. Add the archive to `modules/{id}/{version}.zip`.
6. Update `registry.json`.
7. Submit a Pull Request.

All submissions are subject to validation and maintainer review.

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed requirements.

## Security

FUR distributes third-party Python code.

SHA-256 verifies package integrity, not the trustworthiness of its author or code.

Always review modules before installing them.

For security-related reports, see [SECURITY.md](SECURITY.md).

## License

The repository infrastructure and tooling are distributed under the repository license.

Individual modules retain their own licenses, as declared in their manifests.
