#!/usr/bin/env python3
"""Outward-rounded weak-DSS cubic-strain necessary-bound checker.

The input lower/upper endpoints must already be certified outward bounds from
the profile certificate. This checker never upgrades inconclusive data to proof.
"""
from __future__ import annotations

import argparse
import json
from decimal import Decimal, DecimalException, InvalidOperation, ROUND_CEILING, ROUND_FLOOR, localcontext
from pathlib import Path
from typing import Any

# Truncated decimal expansion is a strict lower bound for pi.
PI_LOWER = Decimal("3.14159265358979323846264338327950288419716939937510")
PRECISION = 100


def _nonnegative_decimal(value: Any, field: str) -> Decimal:
    if not isinstance(value, (str, int, Decimal)) or isinstance(value, bool):
        raise ValueError(f"{field}_must_be_decimal_string_or_integer")
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"{field}_invalid_decimal") from exc
    if not result.is_finite() or result < 0:
        raise ValueError(f"{field}_must_be_finite_nonnegative")
    return result


def _upper_cubic_bound(c_upper: Decimal, denominator: int) -> Decimal:
    if denominator <= 0:
        raise ValueError("denominator_must_be_positive")
    try:
        with localcontext() as down:
            down.prec = PRECISION
            down.rounding = ROUND_FLOOR
            pi4_lower = PI_LOWER ** 4
            denominator_lower = Decimal(denominator) * pi4_lower
        with localcontext() as up:
            up.prec = PRECISION
            up.rounding = ROUND_CEILING
            c3_upper = c_upper ** 3
            result = +(c3_upper / denominator_lower)
    except DecimalException as exc:
        raise ValueError("decimal_range_overflow") from exc
    if not result.is_finite():
        raise ValueError("nonfinite_upper_bound")
    return result


def evaluate_certificate(data: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ValueError("certificate_must_be_object")
    if data.get("certificate_available") is not True:
        return {
            "status": "INCOMPLETE",
            "rejected": False,
            "checks": {},
            "message": "No certificate endpoints supplied; no profile claim tested.",
        }

    c_upper = _nonnegative_decimal(data.get("C_upper"), "C_upper")
    if c_upper <= 0:
        raise ValueError("C_upper_must_be_positive_for_nontrivial_profile")
    a_lower = _nonnegative_decimal(data.get("A_lower"), "A_lower")
    b_lower = _nonnegative_decimal(data.get("B_lower"), "B_lower")

    a_upper = _upper_cubic_bound(c_upper, 108)
    b_upper = _upper_cubic_bound(c_upper, 256)
    checks = {
        "A": {
            "lower": str(a_lower),
            "upper": str(a_upper),
            "rejected": a_lower > a_upper,
            "bound": "C^3/(108*pi^4)",
        },
        "B": {
            "lower": str(b_lower),
            "upper": str(b_upper),
            "rejected": b_lower > b_upper,
            "bound": "C^3/(256*pi^4)",
        },
    }
    rejected = any(item["rejected"] for item in checks.values())
    return {
        "status": "REJECTED" if rejected else "NOT_REJECTED_INCONCLUSIVE",
        "rejected": rejected,
        "checks": checks,
        "message": (
            "At least one certified lower endpoint exceeds the outward upper bound."
            if rejected else
            "No necessary-bound violation detected; this does not validate the certificate."
        ),
        "pi_lower": str(PI_LOWER),
        "precision": PRECISION,
    }


def load_unique_json(path: str | Path) -> dict[str, Any]:
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate_json_key")
            result[key] = value
        return result
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", default=str(Path(__file__).with_name("weak_dss_cubic_bound_certificate.example.json")))
    args = parser.parse_args()
    try:
        report = evaluate_certificate(load_unique_json(args.certificate))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "INVALID_INPUT", "error": str(exc)}, indent=2, sort_keys=True))
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return 1 if report["rejected"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
