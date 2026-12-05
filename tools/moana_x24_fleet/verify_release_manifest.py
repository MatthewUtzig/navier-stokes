#!/usr/bin/env python3
"""Verify every file listed by a Moana release manifest.

This tool is read-only. It never executes release code, downloads dependencies,
or repairs a release. A mismatch must fail closed before worker admission.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

_SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")


def _reject_duplicate_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON object key: {key!r}")
        result[key] = value
    return result


def _safe_relative_path(raw: Any) -> PurePosixPath:
    if not isinstance(raw, str) or not raw:
        raise ValueError("manifest paths must be non-empty strings")
    if "\\" in raw or "\x00" in raw or ":" in raw:
        raise ValueError(f"non-portable or unsafe manifest path: {raw!r}")
    path = PurePosixPath(raw)
    if path.is_absolute() or ".." in path.parts or "." in path.parts:
        raise ValueError(f"manifest path must stay beneath the release root: {raw!r}")
    if str(path) != raw:
        raise ValueError(f"manifest path is not canonical: {raw!r}")
    return path


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _raise_walk_error(error: OSError) -> None:
    raise error


def _listed_tree_files(root: Path, manifest_rel: str) -> set[str]:
    found: set[str] = set()
    for current, dirnames, filenames in os.walk(root, followlinks=False, onerror=_raise_walk_error):
        current_path = Path(current)
        for dirname in list(dirnames):
            child = current_path / dirname
            if child.is_symlink():
                found.add(child.relative_to(root).as_posix())
                dirnames.remove(dirname)
        for filename in filenames:
            child = current_path / filename
            relative = child.relative_to(root).as_posix()
            if relative != manifest_rel:
                found.add(relative)
    return found


def verify_release_manifest(
    release_root: str | os.PathLike[str],
    manifest_name: str = "RELEASE_MANIFEST.json",
    *,
    strict_unlisted: bool = False,
) -> dict[str, Any]:
    root = Path(release_root).resolve(strict=True)
    manifest_rel_path = _safe_relative_path(manifest_name)
    manifest_path = root
    for part in manifest_rel_path.parts:
        manifest_path = manifest_path / part
        if manifest_path.is_symlink():
            raise ValueError("release manifest path must not contain symlinks")
    if not manifest_path.is_file():
        raise ValueError(f"release manifest not found: {manifest_name}")
    manifest_path = manifest_path.resolve(strict=True)
    try:
        manifest_path.relative_to(root)
    except ValueError as exc:
        raise ValueError("release manifest path escapes release root") from exc

    raw = manifest_path.read_bytes()
    try:
        manifest = json.loads(raw.decode("utf-8"), object_pairs_hook=_reject_duplicate_pairs)
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise ValueError(f"invalid release manifest: {exc}") from exc

    if not isinstance(manifest, dict):
        raise ValueError("release manifest root must be a JSON object")
    files = manifest.get("files")
    if not isinstance(files, dict) or not files:
        raise ValueError("release manifest must contain a non-empty files object")

    verified: list[str] = []
    mismatches: list[dict[str, str]] = []
    missing: list[str] = []
    invalid: list[dict[str, str]] = []
    listed: set[str] = set()

    for raw_name, expected in sorted(files.items(), key=lambda item: str(item[0])):
        try:
            relative = _safe_relative_path(raw_name)
        except ValueError as exc:
            invalid.append({"path": str(raw_name), "reason": str(exc)})
            continue

        name = relative.as_posix()
        if name == manifest_rel_path.as_posix():
            invalid.append({"path": name, "reason": "manifest cannot hash itself"})
            continue
        if name in listed:
            invalid.append({"path": name, "reason": "duplicate canonical path"})
            continue
        listed.add(name)

        if not isinstance(expected, str) or not _SHA256.fullmatch(expected):
            invalid.append({"path": name, "reason": "expected SHA-256 must be 64 hexadecimal characters"})
            continue

        candidate = root
        symlink_component = None
        for part in relative.parts:
            candidate = candidate / part
            if candidate.is_symlink():
                symlink_component = candidate.relative_to(root).as_posix()
                break
        if symlink_component is not None:
            invalid.append({"path": name, "reason": f"symlink component rejected: {symlink_component}"})
            continue

        try:
            resolved = candidate.resolve(strict=True)
        except FileNotFoundError:
            missing.append(name)
            continue
        try:
            resolved.relative_to(root)
        except ValueError:
            invalid.append({"path": name, "reason": "resolved path escapes release root"})
            continue
        if not resolved.is_file():
            invalid.append({"path": name, "reason": "manifest entry is not a regular file"})
            continue

        actual = _sha256(resolved)
        if actual.lower() != expected.lower():
            mismatches.append({"path": name, "expected": expected.lower(), "actual": actual})
        else:
            verified.append(name)

    manifest_relative_name = manifest_rel_path.as_posix()
    actual_files = _listed_tree_files(root, manifest_relative_name)
    unlisted = sorted(actual_files - listed)
    missing_from_tree = sorted(listed - actual_files - set(missing))
    for name in missing_from_tree:
        invalid.append({"path": name, "reason": "listed path is not a regular tree file"})

    valid = not (mismatches or missing or invalid or (strict_unlisted and unlisted))
    return {
        "valid": valid,
        "release_id": manifest.get("release_id"),
        "source_commit": manifest.get("source_commit"),
        "manifest_sha256": hashlib.sha256(raw).hexdigest(),
        "listed_count": len(files),
        "verified_count": len(verified),
        "mismatches": mismatches,
        "missing": missing,
        "invalid": invalid,
        "unlisted": unlisted,
        "strict_unlisted": strict_unlisted,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release_root", help="directory containing the release manifest")
    parser.add_argument("--manifest", default="RELEASE_MANIFEST.json")
    parser.add_argument("--strict-unlisted", action="store_true")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args(argv)

    try:
        report = verify_release_manifest(
            args.release_root,
            args.manifest,
            strict_unlisted=args.strict_unlisted,
        )
    except (OSError, ValueError) as exc:
        print(f"INVALID RELEASE: {exc}", file=sys.stderr)
        return 2

    if args.as_json:
        print(json.dumps(report, sort_keys=True, indent=2))
    else:
        state = "PASS" if report["valid"] else "FAIL"
        print(f"{state}: {report['verified_count']}/{report['listed_count']} files verified")
        print(f"source_commit={report['source_commit']}")
        print(f"manifest_sha256={report['manifest_sha256']}")
        for key in ("mismatches", "missing", "invalid", "unlisted"):
            if report[key]:
                print(f"{key}={json.dumps(report[key], sort_keys=True)}")
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
