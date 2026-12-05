#!/usr/bin/env python3
"""Check curated Lean theorem axiom output against comparator allowlists.

Run after a successful Lake build:
    python3 scripts/check_axioms.py

This audits the declarations listed in scripts/PrintAxioms.lean rather than
every declaration under namespace Breakdown. The top-level Challenge modules
intentionally contain sorry placeholders as statement/comparator inputs.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRINT_FILE = ROOT / "scripts" / "PrintAxioms.lean"
ALLOWED_AXIOMS = {"propext", "Quot.sound", "Classical.choice"}

TARGET_RE = re.compile(r"(?m)^\s*#print\s+axioms\s+([A-Za-z0-9_.]+)\s*$")
AXIOM_RE = re.compile(
    r"^\s*'(?P<name>[^']+)'\s+depends on axioms:\s*\[(?P<axioms>[^\]]*)\]\s*$"
)
NO_AXIOMS_RE = re.compile(
    r"^\s*'(?P<name>[^']+)'\s+does not depend on any axioms\s*$"
)


def declared_targets() -> list[str]:
    source = PRINT_FILE.read_text(encoding="utf-8")
    targets = TARGET_RE.findall(source)
    if not targets:
        raise ValueError(f"no axiom targets found in {PRINT_FILE}")
    if len(targets) != len(set(targets)):
        raise ValueError("PrintAxioms.lean contains duplicate theorem targets")
    return targets


def comparator_targets() -> tuple[set[str], list[str]]:
    targets: set[str] = set()
    errors: list[str] = []
    files = sorted(ROOT.glob("comparator*.json"))
    if not files:
        return targets, ["no comparator*.json files found"]

    for path in files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path.name}: cannot read JSON: {exc}")
            continue

        allowed = set(data.get("permitted_axioms", []))
        if allowed != ALLOWED_AXIOMS:
            errors.append(
                f"{path.name}: permitted_axioms {sorted(allowed)} "
                f"does not match {sorted(ALLOWED_AXIOMS)}"
            )

        names = data.get("theorem_names", [])
        if not isinstance(names, list) or not all(
            isinstance(name, str) for name in names
        ):
            errors.append(f"{path.name}: theorem_names must be a list of strings")
            continue
        targets.update(names)

    return targets, errors


def parse_axiom_output(output: str) -> dict[str, set[str]]:
    parsed: dict[str, set[str]] = {}
    for line in output.splitlines():
        match = AXIOM_RE.match(line) or NO_AXIOMS_RE.match(line)
        if not match:
            if "depends on axioms:" in line or "does not depend on any axioms" in line:
                raise ValueError(f"unrecognized axiom output line: {line}")
            continue

        name = match.group("name")
        if name in parsed:
            raise ValueError(f"duplicate axiom output for {name}")
        raw = match.groupdict().get("axioms")
        parsed[name] = {
            item.strip() for item in (raw or "").split(",") if item.strip()
        }

    if not parsed:
        raise ValueError("Lean produced no parseable axiom output")
    return parsed


def validate_parsed(
    parsed: dict[str, set[str]], expected: set[str], comparator: set[str]
) -> list[str]:
    errors: list[str] = []

    missing_from_print = sorted(comparator - expected)
    if missing_from_print:
        errors.append(
            "comparator theorem(s) missing from PrintAxioms.lean: "
            + ", ".join(missing_from_print)
        )

    missing = sorted(expected - set(parsed))
    extra = sorted(set(parsed) - expected)
    if missing:
        errors.append("Lean output missing theorem(s): " + ", ".join(missing))
    if extra:
        errors.append("Lean output contains unlisted theorem(s): " + ", ".join(extra))

    for theorem in sorted(expected & set(parsed)):
        forbidden = sorted(parsed[theorem] - ALLOWED_AXIOMS)
        if forbidden:
            errors.append(
                f"{theorem}: forbidden axiom dependency: {', '.join(forbidden)}"
            )
    return errors


def validate_output(output: str) -> list[str]:
    try:
        expected = set(declared_targets())
    except (OSError, ValueError) as exc:
        return [str(exc)]

    comparator, errors = comparator_targets()
    try:
        parsed = parse_axiom_output(output)
    except ValueError as exc:
        return errors + [str(exc)]

    return errors + validate_parsed(parsed, expected, comparator)


def run_lean() -> str:
    proc = subprocess.run(
        ["lake", "env", "lean", "scripts/PrintAxioms.lean"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    output = proc.stdout + proc.stderr
    if proc.returncode != 0:
        raise RuntimeError(
            f"Lean axiom-print command failed with exit code {proc.returncode}:\n"
            f"{output[-12000:]}"
        )
    return output


def main() -> int:
    try:
        output = run_lean()
    except (OSError, RuntimeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    errors = validate_output(output)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1

    parsed = parse_axiom_output(output)
    comparator, _ = comparator_targets()
    print(
        f"PASS: audited {len(parsed)} declarations; "
        f"{len(comparator)} comparator declarations covered; "
        "all dependencies are in the permitted axiom set."
    )
    for theorem in sorted(parsed):
        axioms = ", ".join(sorted(parsed[theorem])) or "(none)"
        print(f"  {theorem}: {axioms}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
