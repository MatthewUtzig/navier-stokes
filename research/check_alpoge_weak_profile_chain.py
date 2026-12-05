#!/usr/bin/env python3
"""Static source audit for the Alpoge-Buckmaster weak-profile proof chain.

This is not a Lean parser or proof checker. It checks declaration presence and
obvious placeholder/axiom markers in a pinned upstream source checkout.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


REQUIRED = {
    "Breakdown/Defs.lean": (
        "WeakPeriodicSimilarityProfileExists",
        "BreakdownOnSpace",
    ),
    "Breakdown/Weak/OrbitBreakdown.lean": (
        "periodicLerayProfileExists_of_weak",
    ),
    "Breakdown/Weak/Main.lean": (
        "breakdownOnSpace_of_weak",
    ),
    "Breakdown/Weak/StatementsOrbit.lean": (
        "breakdown_on_space_of_weak",
    ),
    "Breakdown/Cert/Assembly.lean": (
        "periodicLerayProfileExists_of_certificate",
    ),
    "Breakdown/Cert/Main.lean": (
        "breakdownOnSpace_of_certificate",
    ),
}
OBVIOUS_UNSAFE = re.compile(
    r"\bsorry\b|\badmit\b|^\s*axiom\s|^\s*opaque\s", re.MULTILINE
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lean-root", type=Path, required=True)
    parser.add_argument("--expected-commit", default="")
    args = parser.parse_args()

    lean_root = args.lean_root.resolve()
    repo_root = lean_root.parent
    if not lean_root.is_dir():
        print(f"FAIL: Lean source directory not found: {lean_root}", file=sys.stderr)
        return 2

    if args.expected_commit:
        try:
            actual = subprocess.run(
                ["git", "-C", str(repo_root), "rev-parse", "HEAD"],
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
        except (OSError, subprocess.CalledProcessError) as exc:
            print(f"FAIL: cannot read upstream git revision: {exc}", file=sys.stderr)
            return 2
        if not actual.startswith(args.expected_commit):
            print(
                f"FAIL: expected commit prefix {args.expected_commit}, got {actual}",
                file=sys.stderr,
            )
            return 1
        print(f"PASS: source revision {actual}")

    failures: list[str] = []
    audited: list[Path] = []
    for relative, symbols in REQUIRED.items():
        path = lean_root / relative
        if not path.is_file():
            failures.append(f"missing source file: {relative}")
            continue
        source = path.read_text(encoding="utf-8")
        audited.append(path)
        for symbol in symbols:
            if not re.search(r"\b" + re.escape(symbol) + r"\b", source):
                failures.append(f"missing declaration/reference {symbol} in {relative}")

    for path in audited:
        source = path.read_text(encoding="utf-8")
        if OBVIOUS_UNSAFE.search(source):
            failures.append(f"obvious placeholder/axiom marker in {path.relative_to(lean_root)}")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1

    print(f"PASS: {len(REQUIRED)} proof-chain source files inspected")
    print("PASS: required weak-profile and certificate-chain names found")
    print("PASS: no obvious sorry/admit/axiom/opaque markers in audited files")
    print("NOTE: text scan only; not Lean parsing, kernel checking, or certificate verification")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
