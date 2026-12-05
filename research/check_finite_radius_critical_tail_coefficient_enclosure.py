#!/usr/bin/env python3
"""Exact-rational verifier for the finite-radius DSS tail-coefficient enclosure.

This checks only the algebraic propagation of supplied interval bounds. It does
not certify quadrature, a DSS profile, or the analytic tail constants.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path
from typing import Any


REQUIRED = (
    "E_lower", "E_upper", "G_lower", "G_upper",
    "nu_lower", "nu_upper", "C_G_upper", "C_R_upper",
    "R_lower", "R_upper", "P_upper", "C_W_upper",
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


def sqrt_lower(value: Fraction, bits: int = 128) -> Fraction:
    """Return q <= sqrt(value), using an exact dyadic rational q."""
    require(value >= 0, "square-root input must be nonnegative")
    scale = 1 << bits
    scaled_floor = (value.numerator * scale * scale) // value.denominator
    return Fraction(isqrt(scaled_floor), scale)


def sqrt_upper(value: Fraction, bits: int = 128) -> Fraction:
    """Return q >= sqrt(value), using an exact dyadic rational q."""
    require(value >= 0, "square-root input must be nonnegative")
    scale = 1 << bits
    numerator = value.numerator * scale * scale
    scaled_ceil = (numerator + value.denominator - 1) // value.denominator
    root = isqrt(scaled_ceil)
    if root * root < scaled_ceil:
        root += 1
    return Fraction(root, scale)


def finite_radius_bounds(certificate: dict[str, Any]) -> dict[str, str | bool]:
    missing = [key for key in REQUIRED if key not in certificate]
    require(not missing, f"missing certificate fields: {', '.join(missing)}")
    q = {key: rational(certificate[key], key) for key in REQUIRED}

    e_lo, e_hi = q["E_lower"], q["E_upper"]
    g_lo, g_hi = q["G_lower"], q["G_upper"]
    nu_lo, nu_hi = q["nu_lower"], q["nu_upper"]
    cg_hi, cr_hi = q["C_G_upper"], q["C_R_upper"]
    r_lo, r_hi = q["R_lower"], q["R_upper"]
    p_hi, cw_hi = q["P_upper"], q["C_W_upper"]

    require(0 <= e_lo <= e_hi, "invalid E interval")
    require(0 <= g_lo <= g_hi, "invalid G interval")
    require(0 < nu_lo <= nu_hi, "invalid viscosity interval")
    require(cg_hi >= 0 and cr_hi >= 0, "tail constants must be nonnegative")
    require(1 <= r_lo <= r_hi, "radius interval must satisfy 1 <= R_lower <= R_upper")
    require(p_hi > 0, "P_upper must be positive")
    require(cw_hi > 0, "C_W_upper must be positive")

    cfp_hi = 2 * nu_hi * cg_hi + cr_hi / 2

    lower_numerator = e_lo + 4 * nu_lo * g_lo - cfp_hi / r_lo
    l_lower = max(Fraction(0), lower_numerator / r_hi)

    upper_numerator = (
        e_hi + 4 * nu_hi * g_hi
        + (4 * nu_hi * cg_hi + cfp_hi) / r_lo
    )
    l_upper = upper_numerator / r_lo
    require(l_lower <= l_upper, "computed L interval is inconsistent")

    # 2*pi*P < (44/7)*P_upper; use an outward upper square-root bound.
    denominator_upper = sqrt_upper(Fraction(44, 7) * p_hi)
    if l_lower == 0:
        k_lower = Fraction(0)
    else:
        k_lower = (
            l_lower * sqrt_lower(l_lower)
            / (4 * denominator_upper)
        )

    # 3/(16*pi) > 21/352 because pi < 22/7.
    phase_measure_lower = Fraction(21, 352) * k_lower / (cw_hi ** 3)

    return {
        "L_lower": fraction_text(l_lower),
        "L_upper": fraction_text(l_upper),
        "K_lower": fraction_text(k_lower),
        "phase_measure_lower": fraction_text(phase_measure_lower),
        "input_bounds_independently_validated": False,
        "quadrature_certificate_verified": False,
        "profile_existence_verified": False,
    }


def self_test() -> dict[str, str | bool]:
    # Exact synthetic data: G_inf-G(R)=C_G/R and zero finite-part residual.
    sample = {
        "E_lower": "4/5",
        "E_upper": "4/5",
        "G_lower": "3/4",
        "G_upper": "3/4",
        "nu_lower": "1",
        "nu_upper": "1",
        "C_G_upper": "1/10",
        "C_R_upper": "1/5",
        "R_lower": "2",
        "R_upper": "2",
        "P_upper": "1",
        "C_W_upper": "1",
    }
    result = finite_radius_bounds(sample)
    require(Fraction(result["L_lower"]) == Fraction(73, 40), "sample L lower bound changed")
    require(Fraction(result["L_upper"]) == Fraction(83, 40), "sample L upper bound changed")
    require(Fraction(result["L_lower"]) <= 2 <= Fraction(result["L_upper"]),
            "sample enclosure does not contain the exact L")

    # Deterministic exact-rational family with nonzero tail gap and residual.
    for index in range(1, 40):
        radius = Fraction(index + 1)
        viscosity = Fraction(index + 2, 3)
        c_g = Fraction(index, 100)
        c_r = Fraction(index, 50)
        g_radius = Fraction(index + 1, 4)
        g_infinity = g_radius + c_g / (2 * radius)
        exact_l = Fraction(index + 3, 2)
        residual = (2 * viscosity * c_g + c_r / 2) / (2 * radius)
        energy = exact_l * radius - 4 * viscosity * g_infinity + residual
        require(energy >= 0, "synthetic test generated negative energy")
        cert = {
            "E_lower": fraction_text(energy),
            "E_upper": fraction_text(energy),
            "G_lower": fraction_text(g_radius),
            "G_upper": fraction_text(g_radius),
            "nu_lower": fraction_text(viscosity),
            "nu_upper": fraction_text(viscosity),
            "C_G_upper": fraction_text(c_g),
            "C_R_upper": fraction_text(c_r),
            "R_lower": fraction_text(radius),
            "R_upper": fraction_text(radius),
            "P_upper": "1",
            "C_W_upper": "1",
        }
        enclosure = finite_radius_bounds(cert)
        require(Fraction(enclosure["L_lower"]) <= exact_l <= Fraction(enclosure["L_upper"]),
                f"synthetic enclosure failed at index {index}")

    # Outward square-root checks are exact, including under python -O/-OO.
    for value in (Fraction(0), Fraction(1, 7), Fraction(2), Fraction(81, 16)):
        lo, hi = sqrt_lower(value), sqrt_upper(value)
        require(lo * lo <= value <= hi * hi, "square-root enclosure failed")

    return result


def main() -> int:
    if len(sys.argv) == 1 or sys.argv[1] == "--self-test":
        print(json.dumps(self_test(), indent=2, sort_keys=True))
        return 0
    if len(sys.argv) != 2:
        print("usage: check_finite_radius_critical_tail_coefficient_enclosure.py [certificate.json|--self-test]",
              file=sys.stderr)
        return 2
    try:
        certificate = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        result = finite_radius_bounds(certificate)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(json.dumps({"verified": False, "error": str(exc)}, indent=2), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
