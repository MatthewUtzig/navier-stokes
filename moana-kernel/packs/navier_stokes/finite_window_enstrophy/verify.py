#!/usr/bin/env python3
"""Exact-arithmetic scalar verifier for the finite-window enstrophy theorem.

It verifies only the consequence of supplied outward bounds. It does not
validate the PDE residual, profile hypotheses, interval computations, or
the files named by the evidence hashes.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path
from typing import Any

CERTIFICATE_ID = "ns.dss.finite-window-enstrophy-barrier.v1"
SCHEMA_VERSION = "moana.kernel.certificate.v1"
HASH_RE = re.compile(r"^[a-f0-9]{64}$")
ETA_LIMIT = Fraction(1, 4)


def parse_rational(value: Any, field: str, *, positive: bool = False,
                   nonnegative: bool = False) -> Fraction:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be a rational string")
    try:
        result = Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{field} is not a valid rational") from exc
    if str(result) != value:
        raise ValueError(f"{field} must use reduced canonical rational syntax")
    if positive and result <= 0:
        raise ValueError(f"{field} must be positive")
    if nonnegative and result < 0:
        raise ValueError(f"{field} must be nonnegative")
    return result


def validate_certificate(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ValueError("certificate root must be an object")
    expected = {
        "schema_version", "certificate_id", "domain_id", "window",
        "viscosity", "bounds", "evidence", "example_only",
    }
    if set(data) != expected:
        raise ValueError(f"certificate keys must be exactly {sorted(expected)}")
    if data["schema_version"] != SCHEMA_VERSION:
        raise ValueError("unsupported certificate schema_version")
    if data["certificate_id"] != CERTIFICATE_ID:
        raise ValueError("unsupported certificate_id")
    if data["domain_id"] != "pde.navier-stokes":
        raise ValueError("unsupported domain_id")
    if type(data["example_only"]) is not bool:
        raise ValueError("example_only must be boolean")

    window = data["window"]
    if not isinstance(window, dict) or set(window) != {"s0", "s1"}:
        raise ValueError("window must contain exactly s0 and s1")
    s0 = parse_rational(window["s0"], "window.s0")
    s1 = parse_rational(window["s1"], "window.s1")
    if s1 <= s0:
        raise ValueError("window.s1 must be greater than window.s0")

    nu = parse_rational(data["viscosity"], "viscosity", positive=True)
    bounds = data["bounds"]
    bound_keys = {"A_lower", "C_upper", "endpoint_gap_upper"}
    if not isinstance(bounds, dict) or set(bounds) != bound_keys:
        raise ValueError(f"bounds must contain exactly {sorted(bound_keys)}")
    area = parse_rational(bounds["A_lower"], "bounds.A_lower", positive=True)
    residual = parse_rational(bounds["C_upper"], "bounds.C_upper", nonnegative=True)
    endpoint = parse_rational(bounds["endpoint_gap_upper"],
                              "bounds.endpoint_gap_upper", nonnegative=True)

    evidence = data["evidence"]
    evidence_keys = {"profile_sha256", "residual_sha256", "bound_method", "precision_bits"}
    if not isinstance(evidence, dict) or set(evidence) != evidence_keys:
        raise ValueError(f"evidence must contain exactly {sorted(evidence_keys)}")
    for key in ("profile_sha256", "residual_sha256"):
        if not isinstance(evidence[key], str) or not HASH_RE.fullmatch(evidence[key]):
            raise ValueError(f"evidence.{key} must be 64 lowercase hexadecimal characters")
    if type(evidence["precision_bits"]) is not int or evidence["precision_bits"] < 1:
        raise ValueError("evidence.precision_bits must be a positive integer")
    method = evidence["bound_method"]
    if data["example_only"]:
        if method != "synthetic-example":
            raise ValueError("example_only certificates must use synthetic-example method")
    elif method not in {"arb-interval", "flint-interval", "exact-analytic"}:
        raise ValueError("non-example certificates require an approved bound_method")

    return {
        "s0": s0, "s1": s1, "nu": nu, "area_lower": area,
        "residual_upper": residual, "endpoint_gap_upper": endpoint,
        "evidence": evidence, "example_only": data["example_only"],
    }


def atan_alternating_partial(x: Fraction, terms: int) -> Fraction:
    """Alternating arctan partial sum; even terms lower, odd terms upper."""
    return sum(((-1) ** k) * x ** (2 * k + 1) / (2 * k + 1)
               for k in range(terms))


def machin_pi_lower() -> Fraction:
    # Machin: pi = 16 atan(1/5) - 4 atan(1/239).
    # 24 terms give a lower bound for atan(1/5); 9 give an upper
    # bound for atan(1/239), hence this combination is a lower bound for pi.
    a_lower = atan_alternating_partial(Fraction(1, 5), 24)
    b_upper = atan_alternating_partial(Fraction(1, 239), 9)
    result = 16 * a_lower - 4 * b_upper
    if result <= 0:
        raise ArithmeticError("Machin lower enclosure unexpectedly nonpositive")
    return result


def sqrt_lower(value: Fraction, digits: int = 40) -> Fraction:
    if value < 0:
        raise ValueError("square-root argument must be nonnegative")
    scale = 10 ** digits
    integer = (value.numerator * scale**2) // value.denominator
    return Fraction(isqrt(integer), scale)


def fourth_root_lower(value: Fraction, digits: int = 40) -> Fraction:
    if value < 0:
        raise ValueError("fourth-root argument must be nonnegative")
    scale = 10 ** digits
    integer = (value.numerator * scale**4) // value.denominator
    return Fraction(isqrt(isqrt(integer)), scale)


def rational_text(value: Fraction) -> str:
    return str(value)


def verify_certificate(data: Any) -> dict[str, Any]:
    parsed = validate_certificate(data)
    area = parsed["area_lower"]
    residual = parsed["residual_upper"]
    endpoint = parsed["endpoint_gap_upper"]
    nu = parsed["nu"]

    eta = residual / area + endpoint / (2 * area**2)
    example_only = parsed["example_only"]
    satisfied = eta < ETA_LIMIT
    status = (
        "example-only-budget-satisfied" if example_only else "budget-satisfied"
    ) if satisfied else (
        "example-only-budget-not-satisfied" if example_only else "budget-not-satisfied"
    )

    report: dict[str, Any] = {
        "schema_version": "moana.kernel.certificate-result.v1",
        "certificate_id": CERTIFICATE_ID,
        "status": status,
        "eta_upper": rational_text(eta),
        "eta_limit": "1/4",
        "example_only": example_only,
        "rms_gradient_lower_bound_rational": None,
        "components": None,
        "input_bounds_independently_validated": False,
        "source_hashes_rehashed": False,
        "notes": [
            "Only the scalar consequence of the supplied outward bounds is checked.",
            "Input interval bounds are assumed, not independently recomputed.",
            "Evidence hashes are syntax-checked but source files are not fetched or rehashed.",
            "No PDE residual, smoothness, decay, profile existence, or blow-up claim is verified.",
        ],
    }
    if not satisfied:
        report["notes"].append("The combined defect budget is not below 1/4; no positive bound follows from this theorem.")
        return report

    defect = 1 - 4 * eta
    sqrt6 = sqrt_lower(Fraction(6))
    pi = machin_pi_lower()
    nu_three_quarters = fourth_root_lower(nu**3)
    defect_fourth_root = fourth_root_lower(defect)
    lower_bound = 3 * sqrt6 * pi * nu_three_quarters * defect_fourth_root

    report["rms_gradient_lower_bound_rational"] = rational_text(lower_bound)
    report["components"] = {
        "sqrt6_lower": rational_text(sqrt6),
        "pi_lower": rational_text(pi),
        "nu_three_quarters_lower": rational_text(nu_three_quarters),
        "defect_fourth_root_lower": rational_text(defect_fourth_root),
    }
    report["notes"].append(
        "The reported rational lower bound is outward-safe given the supplied bounds and the exact theorem."
    )
    return report


def example_certificate() -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "certificate_id": CERTIFICATE_ID,
        "domain_id": "pde.navier-stokes",
        "window": {"s0": "0", "s1": "1"},
        "viscosity": "1",
        "bounds": {
            "A_lower": "2",
            "C_upper": "1/8",
            "endpoint_gap_upper": "1/4",
        },
        "evidence": {
            "profile_sha256": "0" * 64,
            "residual_sha256": "1" * 64,
            "bound_method": "synthetic-example",
            "precision_bits": 128,
        },
        "example_only": True,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", help="certificate JSON file")
    parser.add_argument("--self-test", action="store_true",
                        help="run a synthetic example; does not certify a profile")
    args = parser.parse_args(argv)
    try:
        if args.self_test:
            report = verify_certificate(example_certificate())
        elif args.certificate:
            report = verify_certificate(json.loads(Path(args.certificate).read_text()))
        else:
            parser.error("provide a certificate path or --self-test")
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0 if report["status"] in {"budget-satisfied", "example-only-budget-satisfied"} else 1
    except (OSError, json.JSONDecodeError, ValueError, ArithmeticError) as exc:
        print(json.dumps({"status": "invalid-certificate", "error": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
