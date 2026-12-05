#!/usr/bin/env python3
"""Exact-rational propagation from positive DSS trace to nonzero tangent bounds.

This checks only algebraic constant propagation. It does not validate PDE,
profile, certificate, pressure, compactness, or tracking hypotheses.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from math import isqrt
import json
from pathlib import Path
from typing import Any


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def rational(value: Any, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} is not a valid rational") from exc


def sqrt_lower(value: Fraction, scale: int = 1 << 80) -> Fraction:
    require(value >= 0, "sqrt_lower requires a nonnegative value")
    n = (value.numerator * scale * scale) // value.denominator
    return Fraction(isqrt(n), scale)


def sqrt_upper(value: Fraction, scale: int = 1 << 80) -> Fraction:
    require(value >= 0, "sqrt_upper requires a nonnegative value")
    scaled_ceil = (
        value.numerator * scale * scale + value.denominator - 1
    ) // value.denominator
    root = isqrt(scaled_ceil)
    if root * root < scaled_ceil:
        root += 1
    return Fraction(root, scale)


def ceil_sqrt(value: Fraction) -> int:
    require(value >= 0, "ceil_sqrt requires a nonnegative value")
    n = isqrt(value.numerator // value.denominator)
    while n * n * value.denominator < value.numerator:
        n += 1
    while n > 0 and (n - 1) * (n - 1) * value.denominator >= value.numerator:
        n -= 1
    return n


def propagate(data: dict[str, Any]) -> dict[str, Any]:
    l0 = rational(data.get("L_lower"), "L_lower")
    p_upper = rational(data.get("P_upper"), "P_upper")
    nu_upper = rational(data.get("nu_upper"), "nu_upper")
    c_g_upper = rational(data.get("C_G_upper"), "C_G_upper")
    c_r_upper = rational(data.get("C_R_upper"), "C_R_upper")
    c_w_upper = rational(data.get("C_W_upper"), "C_W_upper")

    require(l0 > 0, "L_lower must be positive")
    require(p_upper > 0, "P_upper must be positive")
    require(nu_upper > 0, "nu_upper must be positive")
    require(c_g_upper >= 0, "C_G_upper must be nonnegative")
    require(c_r_upper >= 0, "C_R_upper must be nonnegative")
    require(c_w_upper > 0, "C_W_upper must be positive")

    c_s_upper = 6 * nu_upper * c_g_upper + Fraction(3, 2) * c_r_upper
    r_star = max(1, ceil_sqrt(2 * c_s_upper / l0))

    # K = L^(3/2)/(4 sqrt(2 pi P)); use pi < 22/7.
    k_lower = (
        l0 * sqrt_lower(l0)
        / (4 * sqrt_upper(Fraction(44, 7) * p_upper))
    )

    # From the finite-Lorentz and physical-transfer lemmas:
    # |I_profile| >= K/(32 pi C_W^3), |I_physical| >= K/(64 pi C_W^3).
    # Use 1/(32 pi) > 7/704 and 1/(64 pi) > 7/1408.
    profile_phase_lower = Fraction(7, 704) * k_lower / (c_w_upper ** 3)
    physical_phase_lower = Fraction(7, 1408) * k_lower / (c_w_upper ** 3)

    require(profile_phase_lower <= p_upper, "inconsistent profile phase lower bound")
    require(physical_phase_lower <= p_upper, "inconsistent physical phase lower bound")

    return {
        "trace_constant_upper": str(c_s_upper),
        "every_sphere_trace_radius_lower": r_star,
        "tangent_L2_mass_lower_per_log_unit": str(l0 / 2),
        "tangent_L3_mass_lower_per_log_unit": str(k_lower),
        "profile_bad_phase_measure_lower": str(profile_phase_lower),
        "physical_bad_phase_measure_lower": str(physical_phase_lower),
        "sqrt_scale_bits": 80,
        "pi_upper_used": "22/7",
        "input_bounds_independently_validated": False,
        "profile_existence_verified": False,
        "PDE_or_blowup_verified": False,
    }


def self_test() -> dict[str, Any]:
    sample = {
        "L_lower": "73/40",
        "P_upper": "1",
        "nu_upper": "1",
        "C_G_upper": "1/10",
        "C_R_upper": "1/5",
        "C_W_upper": "1",
    }
    result = propagate(sample)
    require(result["every_sphere_trace_radius_lower"] == 1, "sample radius regression")
    require(Fraction(result["tangent_L2_mass_lower_per_log_unit"]) == Fraction(73, 80),
            "sample L2 mass regression")
    require(Fraction(result["tangent_L3_mass_lower_per_log_unit"]) > 0,
            "sample L3 mass must be positive")
    require(Fraction(result["profile_bad_phase_measure_lower"]) >
            Fraction(result["physical_bad_phase_measure_lower"]),
            "profile phase lower bound must exceed physical transfer bound")
    x = Fraction(7, 13)
    require(sqrt_lower(x) ** 2 <= x <= sqrt_upper(x) ** 2,
            "outward square-root enclosure regression")
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        result = self_test()
    elif args.input:
        result = propagate(json.loads(args.input.read_text()))
    else:
        parser.error("supply --input FILE or --self-test")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
