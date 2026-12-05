#!/usr/bin/env python3
"""Interval validator for the weighted-strain necessary condition.

This tool can reject a candidate profile whose certified intervals violate
the enstrophy/weighted-interpolation inequality. Passing is NOT a profile
existence proof and does not certify the full Navier-Stokes construction.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from typing import Any

# Certified enclosure 2*M_w from check_weighted_hardy_gn_tight_interval.py.
GAMMA_LO = F(11890275173055, 50_000_000_000_000)
GAMMA_HI = F(11890275173056, 50_000_000_000_000)


def parse_fraction(value: Any) -> F:
    """Parse an integer, decimal string, or rational string exactly."""
    if isinstance(value, bool):
        raise ValueError("boolean is not a rational certificate value")
    return F(str(value))


def read_interval(data: dict[str, Any], key: str) -> tuple[F, F]:
    item = data[key]
    lo, hi = parse_fraction(item["lower"]), parse_fraction(item["upper"])
    if lo > hi:
        raise ValueError(f"{key}: lower endpoint exceeds upper endpoint")
    return lo, hi


def sqrt_interval(value: F, digits: int = 12) -> tuple[F, F]:
    """Return rational lower/upper bounds for sqrt(value), no floats."""
    if value < 0:
        raise ValueError("cannot take square root of a negative interval endpoint")
    if value == 0:
        return F(0), F(0)
    scale = 10**digits
    scaled_floor = (value.numerator * scale * scale) // value.denominator
    n = isqrt(scaled_floor)
    lower = F(n, scale)
    if lower * lower == value:
        return lower, lower
    return lower, F(n + 1, scale)


def rational_text(value: F) -> str:
    return f"{value.numerator}/{value.denominator}"


def evaluate_certificate(data: dict[str, Any]) -> dict[str, Any]:
    nu = parse_fraction(data["nu"])
    if nu <= 0:
        raise ValueError("nu must be positive")

    a2_lo, a2_hi = read_interval(data, "A2")
    b2_lo, b2_hi = read_interval(data, "B2")
    if "deltaE" in data:
        de_lo, de_hi = read_interval(data, "deltaE")
    else:
        e0_lo, e0_hi = read_interval(data, "E0")
        e1_lo, e1_hi = read_interval(data, "E1")
        de_lo, de_hi = e1_lo - e0_hi, e1_hi - e0_lo

    if "residual_pairing" in data:
        residual_lo, residual_hi = read_interval(data, "residual_pairing")
    elif "residual_l2" in data:
        residual_l2_lo, residual_l2_hi = read_interval(data, "residual_l2")
        if residual_l2_lo < 0:
            raise ValueError("residual_l2 must be nonnegative")
        a_hi = sqrt_interval(a2_hi)[1]
        residual_bound = a_hi * residual_l2_hi
        residual_lo, residual_hi = -residual_bound, residual_bound
    else:
        raise ValueError("provide residual_pairing or residual_l2")

    lam_lo, lam_hi = read_interval(data, "Lambda")
    if a2_lo <= 0 or b2_lo <= 0:
        raise ValueError("A2 and B2 lower endpoints must be strictly positive")
    if lam_lo < 0:
        raise ValueError("weighted principal-strain envelope must be nonnegative")

    ab_lo, _ = sqrt_interval(a2_lo * b2_lo)
    _, ab_hi = sqrt_interval(a2_hi * b2_hi)

    # T = nu*B2 + A2/4 + deltaE/2 - residual_pairing.
    t_lo = nu * b2_lo + a2_lo / 4 + de_lo / 2 - residual_hi
    t_hi = nu * b2_hi + a2_hi / 4 + de_hi / 2 - residual_lo

    rhs_lo = lam_lo * GAMMA_LO * ab_lo
    rhs_hi = lam_hi * GAMMA_HI * ab_hi

    if t_lo > rhs_hi:
        status = "REJECTED"
        interpretation = (
            "Every value in the supplied intervals violates the necessary "
            "weighted-strain enstrophy inequality."
        )
    elif t_hi <= rhs_lo:
        status = "NECESSARY_CONDITION_PASSED"
        interpretation = (
            "The necessary inequality is satisfied throughout the supplied "
            "intervals; this does not prove profile existence or blow-up."
        )
    else:
        status = "INCONCLUSIVE"
        interpretation = (
            "The interval enclosures overlap the necessary-condition boundary; "
            "tighten the certificate intervals."
        )

    return {
        "status": status,
        "interpretation": interpretation,
        "nu": rational_text(nu),
        "A2": [rational_text(a2_lo), rational_text(a2_hi)],
        "B2": [rational_text(b2_lo), rational_text(b2_hi)],
        "deltaE": [rational_text(de_lo), rational_text(de_hi)],
        "residual_pairing": [rational_text(residual_lo), rational_text(residual_hi)],
        "Lambda": [rational_text(lam_lo), rational_text(lam_hi)],
        "gamma_2Mw": [rational_text(GAMMA_LO), rational_text(GAMMA_HI)],
        "AB": [rational_text(ab_lo), rational_text(ab_hi)],
        "T": [rational_text(t_lo), rational_text(t_hi)],
        "Lambda_gamma_AB": [rational_text(rhs_lo), rational_text(rhs_hi)],
        "margin_lower_minus_rhs_upper": rational_text(t_lo - rhs_hi),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate_json", type=Path)
    args = parser.parse_args()
    with args.certificate_json.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    result = evaluate_certificate(data)
    print(json.dumps(result, indent=2))
    return 1 if result["status"] == "REJECTED" else 0


if __name__ == "__main__":
    raise SystemExit(main())
