#!/usr/bin/env python3
"""Verify the published Alpoge--Buckmaster certificate SHA-256 before parsing."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import sys

EXPECTED_SHA256 = "3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5"
CHUNK_BYTES = 1024 * 1024


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while chunk := stream.read(CHUNK_BYTES):
            digest.update(chunk)
    return digest.hexdigest()


def verify_certificate(path: str | Path, expected: str = EXPECTED_SHA256) -> tuple[str, str | None]:
    try:
        actual = sha256_file(path)
    except OSError:
        return "unavailable", None
    return ("match" if actual.lower() == expected.lower() else "mismatch", actual)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args(argv)
    status, actual = verify_certificate(args.certificate)
    if status == "match":
        print(f"PASS: SHA-256 matches {EXPECTED_SHA256}")
        return 0
    if status == "unavailable":
        print(f"BLOCKED: certificate is missing or unreadable: {args.certificate}", file=sys.stderr)
        return 1
    print(f"FAIL: expected {EXPECTED_SHA256}; got {actual}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
