from __future__ import annotations

import hashlib
import json
import stat
import sys
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent

REGISTRY_PATH = ROOT / "registry.json"
REGISTRY_SCHEMA_PATH = ROOT / "schemas" / "registry.schema.json"
MODULE_SCHEMA_PATH = ROOT / "schemas" / "module.schema.json"

MAX_MANIFEST_SIZE = 1024 * 1024

errors: list[str] = []


def error(message: str) -> None:
    errors.append(message)
    print(f"[ERROR] {message}")


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        error(f"Cannot load {path.relative_to(ROOT)}: {exc}")
        return None


def validate_schema(
    data: Any,
    schema: dict[str, Any],
    name: str,
) -> bool:
    validator = Draft202012Validator(
        schema,
        format_checker=FormatChecker(),
    )

    validation_errors = sorted(
        validator.iter_errors(data),
        key=lambda item: list(item.absolute_path),
    )

    for validation_error in validation_errors:
        location = ".".join(map(str, validation_error.absolute_path))
        error(f"{name}: {location}: {validation_error.message}")

    return not validation_errors


def safe_archive_path(value: str) -> Path | None:
    if "\\" in value or value.startswith("/"):
        error(f"Invalid archive path: {value}")
        return None

    parts = value.split("/")

    if any(part in ("", ".", "..") for part in parts):
        error(f"Unsafe archive path: {value}")
        return None

    path = (ROOT / Path(*parts)).resolve()

    if not path.is_relative_to(ROOT.resolve()):
        error(f"Archive path escapes repository: {value}")
        return None

    return path


def validate_zip_path(name: str) -> bool:
    if "\\" in name or name.startswith("/"):
        return False

    parts = name.rstrip("/").split("/")

    return not any(part in ("", ".", "..") for part in parts)


def validate_archive(
    archive_path: Path,
    module_id: str,
    version: str,
    module_schema: dict[str, Any],
) -> None:
    try:
        with zipfile.ZipFile(archive_path) as archive:
            members = archive.infolist()
            filenames: set[str] = set()

            for member in members:
                name = member.filename

                if not validate_zip_path(name):
                    error(f"{archive_path.name}: unsafe ZIP path: {name}")
                    continue

                if name in filenames:
                    error(f"{archive_path.name}: duplicate ZIP entry: {name}")

                filenames.add(name)

                mode = member.external_attr >> 16
                if stat.S_ISLNK(mode):
                    error(f"{archive_path.name}: symlinks are not allowed: {name}")

            required_files = {
                "fear-module.json",
                "uv.lock",
            }

            missing = required_files - filenames

            for filename in sorted(missing):
                error(f"{archive_path.name}: missing {filename} in ZIP root")

            if "fear-module.json" not in filenames:
                return

            manifest_info = archive.getinfo("fear-module.json")

            if manifest_info.file_size > MAX_MANIFEST_SIZE:
                error(f"{archive_path.name}: manifest is too large")
                return

            manifest = json.loads(archive.read("fear-module.json").decode("utf-8"))

            if not validate_schema(
                manifest,
                module_schema,
                f"{archive_path.name}/fear-module.json",
            ):
                return

            if manifest.get("id") != module_id:
                error(
                    f"{archive_path.name}: manifest ID "
                    f"does not match registry ID {module_id}"
                )

            if manifest.get("version") != version:
                error(
                    f"{archive_path.name}: manifest version "
                    f"does not match registry version {version}"
                )

            entrypoint = manifest.get("entrypoint")

            if not isinstance(entrypoint, str):
                error(f"{archive_path.name}: invalid entrypoint")
                return

            if not validate_zip_path(entrypoint):
                error(f"{archive_path.name}: unsafe entrypoint: {entrypoint}")
            elif entrypoint not in filenames:
                error(
                    f"{archive_path.name}: entrypoint "
                    f"{entrypoint} does not exist in ZIP"
                )

    except (
        zipfile.BadZipFile,
        KeyError,
        OSError,
        UnicodeDecodeError,
        json.JSONDecodeError,
    ) as exc:
        error(f"{archive_path.name}: invalid ZIP archive: {exc}")


def calculate_sha256(path: Path) -> str:
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def validate_registry(
    registry: dict[str, Any],
    module_schema: dict[str, Any],
) -> None:
    modules = registry.get("modules", {})

    for module_id, module_data in modules.items():
        versions = module_data.get("versions", {})
        latest = module_data.get("latest")

        if latest not in versions:
            error(f"{module_id}: latest version {latest} does not exist")

        for version, version_data in versions.items():
            archive_value = version_data.get("archive")
            expected_hash = version_data.get("sha256")

            if not isinstance(archive_value, str):
                error(f"{module_id}@{version}: invalid archive path")
                continue

            archive_path = safe_archive_path(archive_value)

            if archive_path is None:
                continue

            if not archive_path.is_file():
                error(f"{module_id}@{version}: archive not found: {archive_value}")
                continue

            actual_hash = calculate_sha256(archive_path)

            if actual_hash != expected_hash:
                error(
                    f"{module_id}@{version}: SHA-256 mismatch "
                    f"(expected {expected_hash}, got {actual_hash})"
                )
                continue

            validate_archive(
                archive_path,
                module_id,
                version,
                module_schema,
            )

            print(f"[OK] {module_id}@{version}")


def main() -> int:
    registry_schema = load_json(REGISTRY_SCHEMA_PATH)
    module_schema = load_json(MODULE_SCHEMA_PATH)
    registry = load_json(REGISTRY_PATH)

    if not all((registry_schema, module_schema, registry)):
        return 1

    validate_schema(
        registry,
        registry_schema,
        "registry.json",
    )

    validate_registry(registry, module_schema)

    if errors:
        print(f"\nValidation failed: {len(errors)} error(s)")
        return 1

    print("\nValidation successful!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
