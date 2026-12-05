#!/usr/bin/env python3
"""Check interval compatibility with the period-averaged DSS enstrophy identity."""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

from b40_tree_matrix_reference import CheckFailure, Interval

SCHEMA = "dss-enstrophy-balance-real-v1"


def _positive_fraction(raw: Any, label: str) -> Fraction:
    if isinstance(raw, (bool, float)):
        raise CheckFailure(f"{label}: expected an exact rational, not float/bool")
    try:
        value = Fraction(raw)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise CheckFailure(f"{label}: invalid rational") from exc
    if value <= 0:
        raise CheckFailure(f"{label}: must be positive")
    return value


def _nonnegative_fraction(raw: Any, label: str) -> Fraction:
    if isinstance(raw, (bool, float)):
        raise CheckFailure(f"{label}: expected an exact rational, not float/bool")
    try:
        value = Fraction(raw)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise CheckFailure(f"{label}: invalid rational") from exc
    if value < 0:
        raise CheckFailure(f"{label}: must be nonnegative")
    return value


def _interval(raw: Any, label: str, nonnegative: bool = False) -> Interval:
    try:
        value = Interval.parse(raw)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise CheckFailure(f"{label}: invalid exact interval") from exc
    if nonnegative and value.lo < 0:
        raise CheckFailure(f"{label}: interval must be nonnegative")
    return value


def verify_payload(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict) or payload.get("schema") != SCHEMA:
        raise CheckFailure(f"expected schema {SCHEMA!r}")
    nu = _positive_fraction(payload.get("nu"), "nu")
    epsilon = _nonnegative_fraction(
        payload.get("cutoff_error_upper"), "cutoff_error_upper"
    )
    enstrophy = _interval(payload.get("enstrophy"), "enstrophy", True)
    dissipation = _interval(payload.get("dissipation"), "dissipation", True)
    stretching = _interval(payload.get("stretching"), "stretching")

    required = enstrophy * Fraction(1, 4) + dissipation * nu
    residual = stretching - required
    allowed = Interval(-epsilon, epsilon)

    if residual.hi < allowed.lo or residual.lo > allowed.hi:
        status = "INCOMPATIBLE"
    elif residual.lo >= allowed.lo and residual.hi <= allowed.hi:
        status = "CERTIFIED_WITHIN_FLUX_BUDGET"
    else:
        status = "COMPATIBLE_BUT_INTERVAL_TOO_WIDE"

    return {
        "schema": SCHEMA,
        "status": status,
        "nu": str(nu),
        "cutoff_error_upper": str(epsilon),
        "required_stretching": str(required),
        "stretching": str(stretching),
        "residual": str(residual),
        "allowed_residual": str(allowed),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check period-averaged DSS enstrophy-balance interval consistency."
    )
    parser.add_argument("payload", type=Path)
    args = parser.parse_args(argv)
    try:
        payload = json.loads(args.payload.read_text())
        report = verify_payload(payload)
    except (OSError, json.JSONDecodeError, CheckFailure) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"{report['status']}: residual {report['residual']} "
          f"must lie in {report['allowed_residual']}")
    print(f"required stretching: {report['required_stretching']}")
    return 0 if report["status"] != "INCOMPATIBLE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
