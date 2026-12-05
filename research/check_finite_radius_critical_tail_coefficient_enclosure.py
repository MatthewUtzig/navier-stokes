#!/usr/bin/env python3
"""Exact-rational finite-radius enclosure for the DSS critical-tail coefficient.

The sign convention is E(R) - L*R - 4*nu*G_inf = error.
Tail constants are derived from C_W and C_grad using pi < 22/7 and the
C1-only canonical pressure-value estimate. This validates interval arithmetic,
not the analytic tail hypotheses, profile existence, or quadrature certificates.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from typing import Any


REQUIRED = (
    "E_lower",
    "E_upper",
    "G_lower",
    "G_upper",
    "nu_lower",
    "nu_upper",
    "R_lower",
    "R_upper",
    "P_upper",
    "C_W_upper",
    "C_grad_upper",
)
PI_UPPER = F(22, 7)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def rational(value: Any, name: str) -> F:
    # JSON floating-point numbers are rejected: their binary-to-decimal
    # conversion is not an outward interval enclosure. Use integer or
    # explicit rational/decimal strings for proof-critical inputs.
    if isinstance(value, bool) or not isinstance(value, (int, str)):
        raise ValueError(f"{name} must be an integer or exact rational string")
    try:
        return F(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} must be an exact rational value") from exc


def sqrt_lower(value: F, digits: int = 80) -> F:
    require(value >= 0, "sqrt_lower requires a nonnegative value")
    scale = 10**digits
    n = (value.numerator * scale * scale) // value.denominator
    return F(isqrt(n), scale)


def sqrt_upper(value: F, digits: int = 80) -> F:
    require(value >= 0, "sqrt_upper requires a nonnegative value")
    scale = 10**digits
    numerator = value.numerator * scale * scale
    n = (numerator + value.denominator - 1) // value.denominator
    root = isqrt(n)
    if root * root < n:
        root += 1
    return F(root, scale)


def derive_tail_constants(
    p_upper: F, cw_upper: F, cgrad_upper: F, nu_upper: F
) -> tuple[F, F, F, F]:
    """Return C_q*, C_G*, C_R*, C_FP* using pi < 22/7."""
    c_q_star = cw_upper**2 + F(41, 2) * cw_upper * cgrad_upper
    c_g_upper = 4 * PI_UPPER * p_upper * cgrad_upper**2
    c_r_upper = (
        8 * PI_UPPER * p_upper * cw_upper**3
        + 16 * PI_UPPER * p_upper * cw_upper * c_q_star
        + 16 * PI_UPPER * nu_upper * p_upper * cw_upper * cgrad_upper
    )
    c_fp_upper = 2 * nu_upper * c_g_upper + c_r_upper / 2
    return c_q_star, c_g_upper, c_r_upper, c_fp_upper


def l_interval_from_tail_constants(
    e_lower: F,
    e_upper: F,
    g_lower: F,
    g_upper: F,
    nu_lower: F,
    nu_upper: F,
    r_lower: F,
    r_upper: F,
    c_g_upper: F,
    c_r_upper: F,
) -> tuple[F, F, F]:
    """Enclose L from E-LR-4nu*G_inf = error and the G tail bound."""
    c_fp_upper = 2 * nu_upper * c_g_upper + c_r_upper / 2
    lower_numerator = (
        e_lower
        - 4 * nu_upper * (g_upper + c_g_upper / r_lower)
        - c_fp_upper / r_lower
    )
    upper_numerator = (
        e_upper
        - 4 * nu_lower * g_lower
        + c_fp_upper / r_lower
    )
    require(upper_numerator >= 0,
            "inconsistent intervals: L>=0 but the certified upper numerator is negative")
    l_lower = max(F(0), lower_numerator / r_upper)
    l_upper = upper_numerator / r_lower
    require(l_lower <= l_upper, "computed L interval is empty")
    return l_lower, l_upper, c_fp_upper


def finite_radius_bounds(data: dict[str, Any]) -> dict[str, F]:
    missing = [key for key in REQUIRED if key not in data]
    require(not missing, f"missing required fields: {', '.join(missing)}")
    x = {key: rational(data[key], key) for key in REQUIRED}

    e_lo, e_hi = x["E_lower"], x["E_upper"]
    g_lo, g_hi = x["G_lower"], x["G_upper"]
    nu_lo, nu_hi = x["nu_lower"], x["nu_upper"]
    r_lo, r_hi = x["R_lower"], x["R_upper"]
    p_hi = x["P_upper"]
    cw_hi = x["C_W_upper"]
    cgrad_hi = x["C_grad_upper"]

    require(0 <= e_lo <= e_hi, "invalid E interval")
    require(0 <= g_lo <= g_hi, "invalid G interval")
    require(0 < nu_lo <= nu_hi, "invalid viscosity interval")
    require(1 <= r_lo <= r_hi, "radii must satisfy 1 <= R_lower <= R_upper")
    require(p_hi > 0, "P_upper must be positive")
    require(cw_hi > 0, "C_W_upper must be positive")
    require(cgrad_hi >= 0, "C_grad_upper must be nonnegative")

    c_q_star, c_g_hi, c_r_hi, c_fp_hi = derive_tail_constants(
        p_hi, cw_hi, cgrad_hi, nu_hi
    )
    l_lo, l_hi, c_fp_check = l_interval_from_tail_constants(
        e_lo, e_hi, g_lo, g_hi, nu_lo, nu_hi, r_lo, r_hi, c_g_hi, c_r_hi
    )
    require(c_fp_check == c_fp_hi, "internal C_FP propagation mismatch")

    k_lower = F(0)
    phase_measure_lower = F(0)
    if l_lo > 0:
        # K = L^(3/2)/(4*sqrt(2*pi*P)); use 2*pi < 44/7.
        denominator_sqrt_upper = sqrt_upper(F(44, 7) * p_hi)
        k_lower = l_lo * sqrt_lower(l_lo) / (4 * denominator_sqrt_upper)
        # 3/(16*pi) > 21/352 because pi < 22/7.
        # This is an absolute measure in similarity time, not a
        # normalized fraction of the period. A lower bound larger than
        # P_upper would make the supplied certificate intervals inconsistent.
        phase_measure_lower = F(21, 352) * k_lower / cw_hi**3
        require(phase_measure_lower <= p_hi,
                "phase-measure lower bound exceeds the certified period upper bound")

    return {
        "C_q_star_upper": c_q_star,
        "C_G_upper": c_g_hi,
        "C_R_upper": c_r_hi,
        "C_FP_upper": c_fp_hi,
        "L_lower": l_lo,
        "L_upper": l_hi,
        "K_lower": k_lower,
        "phase_measure_lower": phase_measure_lower,
    }


def self_test() -> None:
    # Proof-critical JSON inputs must not silently accept binary floats.
    require(rational("0.1", "decimal-string") == F(1, 10),
            "exact decimal-string parsing failed")
    try:
        rational(0.1, "binary-float")
    except ValueError:
        pass
    else:
        raise ValueError("binary floating-point input must be rejected")

    # Exact regression: E = L*R + 4*nu*G_inf with zero tail error.
    # The corrected formula returns L=2 exactly; the old plus-sign formula
    # would return 2.008 and therefore fails this test.
    exact = l_interval_from_tail_constants(
        F(1002, 5), F(1002, 5), F(1, 10), F(1, 10),
        F(1), F(1), F(100), F(100), F(0), F(0)
    )
    require(exact[0] == F(2) and exact[1] == F(2),
            "finite-part sign regression failed")

    # Nonzero-tail example: L=2, G(R)=1/10, G_inf=3/20,
    # E(R)=L*R+4*nu*G_inf, R=100, nu=P=C_W=C_grad=1.
    example = {
        "E_lower": "1003/5",
        "E_upper": "1003/5",
        "G_lower": "1/10",
        "G_upper": "1/10",
        "nu_lower": "1",
        "nu_upper": "1",
        "R_lower": "100",
        "R_upper": "100",
        "P_upper": "1",
        "C_W_upper": "1",
        "C_grad_upper": "1",
    }
    result = finite_radius_bounds(example)
    require(result["L_lower"] <= 2 <= result["L_upper"],
            "nonzero-tail interval must contain the synthetic L=2")
    require(result["L_lower"] > 0,
            "synthetic example should certify a positive L lower bound")
    require(result["C_q_star_upper"] == F(43, 2),
            "C1 pressure-tail constant mismatch")
    require(result["C_G_upper"] == F(88, 7),
            "C_G upper-bound propagation mismatch")
    require(result["C_R_upper"] == F(8096, 7),
            "C_R upper-bound propagation mismatch")
    require(result["K_lower"] > 0 and result["phase_measure_lower"] > 0,
            "positive L must give positive downstream lower bounds")

    # The phase-measure bound is absolute, not normalized to [0,1].
    # A period longer than one may legitimately have a measure lower bound > 1.
    long_period = {
        "E_lower": "10000",
        "E_upper": "10000",
        "G_lower": "0",
        "G_upper": "0",
        "nu_lower": "1",
        "nu_upper": "1",
        "R_lower": "100",
        "R_upper": "100",
        "P_upper": "10",
        "C_W_upper": "1",
        "C_grad_upper": "0",
    }
    long_period_result = finite_radius_bounds(long_period)
    require(long_period_result["phase_measure_lower"] > 1,
            "absolute phase measure should be allowed to exceed one")
    require(long_period_result["phase_measure_lower"] <= 10,
            "absolute phase measure must not exceed P_upper")

    # Outward square-root checks on exact rational values.
    for value in (F(0), F(1, 4), F(2), F(1001, 37)):
        lo, hi = sqrt_lower(value), sqrt_upper(value)
        require(lo * lo <= value <= hi * hi,
                "square-root enclosure is not outward")

    print("PASS: corrected finite-part sign regression")
    print("PASS: derived C1 pressure, gradient-tail and boundary-flux constants")
    print("PASS: exact-rational two-sided L interval contains synthetic L=2")
    print("PASS: outward square-root and positive critical-L3 lower bounds")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", help="JSON file with certified interval inputs")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        self_test()
        return
    require(args.input is not None, "provide an input JSON file or --self-test")
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    result = finite_radius_bounds(data)
    print(json.dumps({key: str(value) for key, value in result.items()}, indent=2))


if __name__ == "__main__":
    main()
