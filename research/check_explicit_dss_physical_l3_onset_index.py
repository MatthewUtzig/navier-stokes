#!/usr/bin/env python3
"""Exact-rational sufficient onset index for the DSS-to-physical L3 transfer.

This checks the arithmetic of a supplied stability/profile-constant envelope.
It does not validate the analytic hypotheses or any numerical profile data.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path
from typing import Any


REQUIRED = (
    "P_lower", "a_lower", "a_upper", "kappa_lower", "s0_upper",
    "C_e_upper", "R_star_upper", "K_lower",
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def rational(value: Any, name: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an integer or rational string, not a float")
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"{name} is not a valid rational: {value!r}") from exc
    raise ValueError(f"{name} must be an integer or rational string")


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def sqrt_upper(value: Fraction, bits: int = 128) -> Fraction:
    """Return an exact dyadic rational q >= sqrt(value)."""
    require(value >= 0, "square-root input must be nonnegative")
    scale = 1 << bits
    numerator = value.numerator * scale * scale
    scaled_ceil = (numerator + value.denominator - 1) // value.denominator
    root = isqrt(scaled_ceil)
    if root * root < scaled_ceil:
        root += 1
    return Fraction(root, scale)


def ceil_fraction(value: Fraction) -> int:
    require(value >= 0, "ceiling input must be nonnegative")
    return (value.numerator + value.denominator - 1) // value.denominator


def explicit_onset_index(certificate: dict[str, Any]) -> dict[str, str | int | bool]:
    missing = [key for key in REQUIRED if key not in certificate]
    require(not missing, f"missing certificate fields: {', '.join(missing)}")
    q = {key: rational(certificate[key], key) for key in REQUIRED}

    p_lo = q["P_lower"]
    a_lo, a_hi = q["a_lower"], q["a_upper"]
    kappa_lo = q["kappa_lower"]
    s0_hi = q["s0_upper"]
    ce_hi = q["C_e_upper"]
    rstar_hi = q["R_star_upper"]
    k_lo = q["K_lower"]

    require(p_lo > 0, "P_lower must be positive")
    require(0 < a_lo <= a_hi, "require 0 < a_lower <= a_upper")
    require(kappa_lo > 0, "kappa_lower must be positive")
    require(s0_hi >= 0, "s0_upper must be nonnegative")
    require(ce_hi > 0 and rstar_hi > 0 and k_lo > 0,
            "C_e_upper, R_star_upper, and K_lower must be positive")

    lambda_lo = kappa_lo - a_hi / 2
    require(lambda_lo > 0, "need a_upper < 2*kappa_lower")
    b_lo = 3 * lambda_lo * p_lo

    # C_*^3 = C_e^3 * R_*^(3/2) * sqrt(4*pi/3).
    # Use pi < 22/7 and outward rational square-root bounds.
    cstar_cubed_hi = (
        ce_hi ** 3
        * rstar_hi
        * sqrt_upper(rstar_hi)
        * sqrt_upper(Fraction(88, 21))
    )
    d_hi = 32 * cstar_cubed_hi / (k_lo * a_lo)

    # The positive root of b*n^2+n-d=0 is bounded above by this
    # outward-rational expression. e^(b*n) >= 1+b*n then proves
    # n*e^(b*n) >= d.
    root_hi = (sqrt_upper(1 + 4 * b_lo * d_hi) - 1) / (2 * b_lo)
    n_error = max(1, ceil_fraction(root_hi))
    n_stability = max(1, ceil_fraction(s0_hi / p_lo))
    n0 = max(n_error, n_stability)

    quadratic_value = n0 * (1 + b_lo * n0)
    require(quadratic_value >= d_hi, "computed onset index failed its exact quadratic check")

    return {
        "lambda_lower": fraction_text(lambda_lo),
        "b_lower": fraction_text(b_lo),
        "C_star_cubed_upper": fraction_text(cstar_cubed_hi),
        "d_upper": fraction_text(d_hi),
        "n_error": n_error,
        "n_stability": n_stability,
        "n0": n0,
        "quadratic_value": fraction_text(quadratic_value),
        "quadratic_sufficient_condition_verified": True,
        "input_bounds_independently_validated": False,
        "stability_estimate_verified": False,
        "profile_phase_bound_verified": False,
        "physical_solution_error_bound_verified": False,
    }


def self_test() -> dict[str, str | int | bool]:
    sample = {
        "P_lower": "1",
        "a_lower": "1/4",
        "a_upper": "1/4",
        "kappa_lower": "1/2",
        "s0_upper": "1",
        "C_e_upper": "1",
        "R_star_upper": "1",
        "K_lower": "1/10",
    }
    result = explicit_onset_index(sample)
    require(result["n0"] == 48, "synthetic onset-index sample changed")
    require(
        Fraction(result["quadratic_value"]) >= Fraction(result["d_upper"]),
        "sample quadratic sufficient condition failed",
    )

    for index in range(1, 32):
        cert = {
            "P_lower": fraction_text(Fraction(index + 2, 5)),
            "a_lower": "1/5",
            "a_upper": "1/4",
            "kappa_lower": "1/2",
            "s0_upper": fraction_text(Fraction(index, 3)),
            "C_e_upper": fraction_text(Fraction(index, 10)),
            "R_star_upper": fraction_text(Fraction(index + 1, 3)),
            "K_lower": fraction_text(Fraction(1, index + 1)),
        }
        out = explicit_onset_index(cert)
        require(
            Fraction(out["quadratic_value"]) >= Fraction(out["d_upper"]),
            f"quadratic check failed at sample {index}",
        )
        require(out["n0"] >= out["n_stability"] and out["n0"] >= out["n_error"],
                f"max-index check failed at sample {index}")

    return result


def main() -> int:
    if len(sys.argv) == 1 or sys.argv[1] == "--self-test":
        print(json.dumps(self_test(), indent=2, sort_keys=True))
        return 0
    if len(sys.argv) != 2:
        print("usage: check_explicit_dss_physical_l3_onset_index.py [certificate.json|--self-test]",
              file=sys.stderr)
        return 2
    try:
        certificate = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        result = explicit_onset_index(certificate)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(json.dumps({"verified": False, "error": str(exc)}, indent=2), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
