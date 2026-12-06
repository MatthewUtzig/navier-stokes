#!/usr/bin/env python3
"""Static preflight for the Lean proof package's release manifests.

This checks repository metadata and declaration coverage. It does NOT invoke
Lean, run Comparator, or establish the actual axiom set of compiled theorems.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import Any

AXIOM_WHITELIST = {"propext", "Quot.sound", "Classical.choice"}
COMPARATOR_KEYS = {
    "challenge_module",
    "solution_module",
    "theorem_names",
    "permitted_axioms",
    "enable_nanoda",
}
PRINT_RE = re.compile(r"^\s*#print axioms\s+([A-Za-z_][A-Za-z0-9_.]*)\s*$")
QUALIFIED_RE = re.compile(r"^Breakdown(?:\.[A-Za-z_][A-Za-z0-9_]*)+$")
TOOLCHAIN_RE = re.compile(r"^leanprover/lean4:v(\d+\.\d+\.\d+)$")
MATHLIB_REV_RE = re.compile(r"^[0-9a-f]{40}$")


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate_json_key:{key}")
        result[key] = value
    return result


def parse_unique_json(source: str) -> Any:
    return json.loads(source, object_pairs_hook=_reject_duplicate_keys)


def _reachable_modules(root: str, module_sources: dict[str, str]) -> set[str]:
    """Return the top-level Lean modules transitively imported by root."""
    seen: set[str] = set()
    pending = [root]
    while pending:
        module = pending.pop()
        if module in seen or module not in module_sources:
            continue
        seen.add(module)
        imports = re.findall(
            r"(?m)^\s*import\s+([A-Za-z_][A-Za-z0-9_.]*)",
            module_sources[module],
        )
        pending.extend(name for name in imports if name in module_sources)
    return seen


def _git(repo: Path, *args: str, allow_no_match: bool = False) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=False,
        capture_output=True,
        text=True,
    )
    if allow_no_match and result.returncode == 1:
        return ""
    if result.returncode:
        raise RuntimeError(
            f"git {' '.join(args)} failed ({result.returncode}): "
            f"{result.stderr.strip()}"
        )
    return result.stdout


def _declaration_names(grep_output: str) -> set[str]:
    names: set[str] = set()
    for line in grep_output.splitlines():
        match = re.match(
            r"^[0-9a-f]{40}:.+?:[0-9]+:\s*(?:theorem|lemma)\s+"
            r"([A-Za-z_][A-Za-z0-9_]*)\b",
            line,
        )
        if match:
            names.add(match.group(1))
    return names


def audit_snapshot(
    files: dict[str, str],
    paths: set[str],
    proof_declarations: set[str],
    proof_forbidden_hits: list[str],
    revision: str,
) -> tuple[list[str], dict[str, Any]]:
    errors: list[str] = []
    required = {
        "lean/lean-toolchain",
        "lean/lakefile.toml",
        "lean/README.md",
        "lean/Solution.lean",
        "lean/scripts/PrintAxioms.lean",
    }
    for path in sorted(required - paths):
        errors.append(f"required_file_missing:{path}")
    for path in sorted(required - files.keys()):
        errors.append(f"required_file_unreadable:{path}")
    if errors:
        return errors, {}

    try:
        lake = tomllib.loads(files["lean/lakefile.toml"])
    except (tomllib.TOMLDecodeError, TypeError) as exc:
        return [f"lakefile_toml_invalid:{exc}"], {}

    toolchain = files["lean/lean-toolchain"].strip()
    toolchain_match = TOOLCHAIN_RE.fullmatch(toolchain)
    if not toolchain_match:
        errors.append("lean_toolchain_not_pinned_to_release")
        lean_version = None
    else:
        lean_version = toolchain_match.group(1)

    readme_version = re.search(r"Lean v(\d+\.\d+\.\d+)", files["lean/README.md"])
    if not readme_version or readme_version.group(1) != lean_version:
        errors.append("lean_readme_toolchain_version_mismatch")

    requirements = lake.get("require", [])
    mathlib = next(
        (entry for entry in requirements
         if isinstance(entry, dict) and entry.get("name") == "mathlib"),
        None,
    )
    if not isinstance(mathlib, dict) or not MATHLIB_REV_RE.fullmatch(
        str(mathlib.get("rev", ""))
    ):
        errors.append("mathlib_revision_not_pinned_to_full_commit")

    default_targets = lake.get("defaultTargets")
    if not isinstance(default_targets, list) or "Solution" not in default_targets:
        errors.append("lake_default_targets_missing_Solution")

    comparator_paths = sorted(
        path for path in paths
        if re.fullmatch(r"lean/comparator[^/]*\.json", path)
    )
    if not comparator_paths:
        errors.append("no_comparator_manifests_found")

    try:
        print_lines = files["lean/scripts/PrintAxioms.lean"].splitlines()
        print_names = [
            match.group(1)
            for line in print_lines
            if (match := PRINT_RE.fullmatch(line))
        ]
    except KeyError:
        print_names = []

    if not print_names:
        errors.append("print_axioms_manifest_empty")
    if len(print_names) != len(set(print_names)):
        errors.append("print_axioms_manifest_has_duplicate_targets")
    if any(not QUALIFIED_RE.fullmatch(name) for name in print_names):
        errors.append("print_axioms_target_not_fully_qualified")

    module_sources = {
        Path(path).stem: source
        for path, source in files.items()
        if path.startswith("lean/")
        and path.count("/") == 1
        and path.endswith(".lean")
    }
    comparator_names: set[str] = set()
    comparator_count = 0
    for path in comparator_paths:
        source = files.get(path)
        if source is None:
            errors.append(f"comparator_unreadable:{path}")
            continue
        try:
            manifest = parse_unique_json(source)
        except (json.JSONDecodeError, ValueError) as exc:
            errors.append(f"comparator_json_invalid:{path}:{exc}")
            continue
        if not isinstance(manifest, dict):
            errors.append(f"comparator_not_object:{path}")
            continue
        if set(manifest) != COMPARATOR_KEYS:
            errors.append(f"comparator_schema_mismatch:{path}")
            continue

        challenge = manifest.get("challenge_module")
        solution = manifest.get("solution_module")
        theorem_names = manifest.get("theorem_names")
        permitted = manifest.get("permitted_axioms")
        if not isinstance(challenge, str) or not re.fullmatch(
            r"[A-Za-z_][A-Za-z0-9_]*", challenge
        ):
            errors.append(f"challenge_module_invalid:{path}")
            continue
        if solution != "Solution":
            errors.append(f"solution_module_not_Solution:{path}")
        challenge_path = f"lean/{challenge}.lean"
        if challenge_path not in paths:
            errors.append(f"challenge_module_file_missing:{path}:{challenge_path}")
        elif challenge_path not in files:
            errors.append(f"challenge_module_unreadable:{path}:{challenge_path}")
        if not isinstance(default_targets, list) or challenge not in default_targets:
            errors.append(f"challenge_module_not_lake_default_target:{path}")

        if not isinstance(theorem_names, list) or not theorem_names:
            errors.append(f"theorem_names_empty_or_invalid:{path}")
            theorem_names = []
        if any(not isinstance(name, str) or not QUALIFIED_RE.fullmatch(name)
               for name in theorem_names):
            errors.append(f"theorem_name_not_fully_qualified:{path}")
        string_names = [name for name in theorem_names if isinstance(name, str)]
        if len(string_names) != len(set(string_names)):
            errors.append(f"duplicate_theorem_name:{path}")

        if (
            not isinstance(permitted, list)
            or any(not isinstance(item, str) for item in permitted)
            or len(permitted) != len(AXIOM_WHITELIST)
            or set(permitted) != AXIOM_WHITELIST
        ):
            errors.append(f"permitted_axioms_not_exact_whitelist:{path}")
        if manifest.get("enable_nanoda") is not False:
            errors.append(f"nanoda_must_be_disabled:{path}")

        reachable = _reachable_modules(challenge, module_sources)
        challenge_source = "\n".join(
            module_sources[module] for module in sorted(reachable)
        )
        for name in string_names:
            if not QUALIFIED_RE.fullmatch(name):
                continue
            leaf = name.rsplit(".", 1)[-1]
            if not re.search(
                rf"^\s*(?:theorem|lemma)\s+{re.escape(leaf)}\b",
                challenge_source,
                re.M,
            ):
                errors.append(f"challenge_import_closure_theorem_missing:{path}:{name}")
            if leaf not in proof_declarations:
                errors.append(f"solution_proof_declaration_missing:{path}:{name}")
            comparator_names.add(name)
        comparator_count += 1

    missing_prints = sorted(comparator_names - set(print_names))
    for name in missing_prints:
        errors.append(f"comparator_theorem_not_in_PrintAxioms:{name}")

    for hit in proof_forbidden_hits:
        errors.append(f"proof_source_contains_forbidden_token:{hit}")

    summary = {
        "revision": revision,
        "comparator_manifests": comparator_count,
        "comparator_theorems": len(comparator_names),
        "print_axioms_targets": len(print_names),
        "unpaired_print_targets": sorted(set(print_names) - comparator_names),
        "mathlib_revision": mathlib.get("rev") if isinstance(mathlib, dict) else None,
        "lean_toolchain": toolchain,
        "static_only": True,
    }
    return errors, summary


def load_git_snapshot(repo: Path, revision: str) -> tuple[str, dict[str, str], set[str], set[str], list[str]]:
    full_revision = _git(repo, "rev-parse", "--verify", f"{revision}^{{commit}}").strip()
    if not re.fullmatch(r"[0-9a-f]{40}", full_revision):
        raise RuntimeError("revision_did_not_resolve_to_full_commit_sha")
    paths = set(_git(repo, "ls-tree", "-r", "--name-only", full_revision, "--", "lean").splitlines())

    comparator_paths = sorted(
        path for path in paths
        if re.fullmatch(r"lean/comparator[^/]*\.json", path)
    )
    top_level_modules = {
        path for path in paths
        if path.startswith("lean/")
        and path.count("/") == 1
        and path.endswith(".lean")
    }
    needed = {
        "lean/lean-toolchain",
        "lean/lakefile.toml",
        "lean/README.md",
        "lean/Solution.lean",
        "lean/scripts/PrintAxioms.lean",
        *comparator_paths,
        *top_level_modules,
    }
    files = {
        path: _git(repo, "show", f"{full_revision}:{path}")
        for path in needed if path in paths
    }
    for path in comparator_paths:
        try:
            manifest = parse_unique_json(files[path])
        except (json.JSONDecodeError, ValueError):
            continue
        if isinstance(manifest, dict):
            challenge = manifest.get("challenge_module")
            if isinstance(challenge, str) and re.fullmatch(
                r"[A-Za-z_][A-Za-z0-9_]*", challenge
            ):
                challenge_path = f"lean/{challenge}.lean"
                if challenge_path in paths:
                    files[challenge_path] = _git(
                        repo, "show", f"{full_revision}:{challenge_path}"
                    )

    declaration_pattern = (
        r"^[[:space:]]*(theorem|lemma)[[:space:]]+"
        r"[A-Za-z_][A-Za-z0-9_]*"
    )
    declarations = _git(
        repo, "grep", "-n", "-E", declaration_pattern,
        full_revision, "--", "lean/Solution.lean", "lean/Breakdown",
        allow_no_match=True,
    )
    proof_declarations = _declaration_names(declarations)

    forbidden_pattern = (
        r"(^|[^[:alnum:]_])(sorry|admit|axiom|native_decide)([^[:alnum:]_]|$)"
    )
    forbidden = _git(
        repo, "grep", "-n", "-E", forbidden_pattern,
        full_revision, "--", "lean/Solution.lean", "lean/Breakdown",
        allow_no_match=True,
    )
    return full_revision, files, paths, proof_declarations, forbidden.splitlines()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--revision", default="HEAD")
    args = parser.parse_args(argv)
    try:
        revision, files, paths, declarations, forbidden = load_git_snapshot(
            args.repo.resolve(), args.revision
        )
        errors, summary = audit_snapshot(
            files, paths, declarations, forbidden, revision
        )
    except (OSError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if errors:
        for error in errors:
            print(f"FAIL {error}")
        return 1

    print(f"PASS static Lean release-manifest audit at {summary['revision']}")
    print(f"PASS comparator manifests: {summary['comparator_manifests']}")
    print(
        "PASS comparator theorem targets: "
        f"{summary['comparator_theorems']}"
    )
    print(
        "PASS #print axioms targets: "
        f"{summary['print_axioms_targets']}"
    )
    print(
        "INFO printed targets not paired with comparator manifests: "
        f"{len(summary['unpaired_print_targets'])}"
    )
    for name in summary["unpaired_print_targets"]:
        print(f"INFO   {name}")
    print(f"PASS Lean toolchain: {summary['lean_toolchain']}")
    print(f"PASS pinned Mathlib revision: {summary['mathlib_revision']}")
    print("PASS proof-source scan: no sorry/admit/axiom/native_decide tokens")
    print(
        "LIMITATION: static manifest/source check only; it does not execute "
        "Lean, Comparator, or #print axioms."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
