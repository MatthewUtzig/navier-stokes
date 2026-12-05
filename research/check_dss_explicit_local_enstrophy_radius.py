#!/usr/bin/env python3
"""Exact-rational radius and gradient-floor calculator for a DSS profile.

The input bounds must be certified independently. This script checks only
their arithmetic consequences; it does not validate the PDE or tail bound.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path
from typing import Any


def rational(value: Any, name: str) -> Fraction:
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{name} must be an integer or rational string")
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"{name} is not a rational") from exc
    raise ValueError(f"{name} must be an integer or rational string")


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def ceil_fraction(x: Fraction) -> int:
    return -(-x.numerator // x.denominator)


def sqrt_lower(x: Fraction, bits: int = 128) -> Fraction:
    require(x >= 0, "square-root input must be nonnegative")
    scale = 1 << bits
    floor_scaled = (x.numerator * scale * scale) // x.denominator
    return Fraction(isqrt(floor_scaled), scale)


def calculate(bounds: dict[str, Any]) -> dict[str, Any]:
    required = ("B_lower", "C_vorticity_upper", "R0_upper")
    missing = [key for key in required if key not in bounds]
    require(not missing, f"missing fields: {', '.join(missing)}")
    b = rational(bounds["B_lower"], "B_lower")
    c = rational(bounds["C_vorticity_upper"], "C_vorticity_upper")
    r0 = rational(bounds["R0_upper"], "R0_upper")
    require(b > 0, "B_lower must be positive")
    require(c >= 0, "C_vorticity_upper must be nonnegative")
    require(r0 > 0, "R0_upper must be positive")
    required_radius = max(r0, Fraction(176, 7) * c * c / b)
    radius = ceil_fraction(required_radius)
    # Exterior enstrophy <= 4*pi*C^2/R <= B_lower/2, using pi < 22/7.
    local_enstrophy_lower = b / 2
    gradient_lower = sqrt_lower(b) / 2
    return {
        "radius_integer": radius,
        "required_radius_rational": str(required_radius),
        "local_enstrophy_lower": str(local_enstrophy_lower),
        "gradient_L2_lower_dyadic": str(gradient_lower),
        "input_bounds_independently_validated": False,
        "profile_existence_verified": False,
        "vorticity_tail_verified": False,
    }


def self_test() -> dict[str, Any]:
    # B0=2, C0=3, R0=4: required radius is max(4, 792/7), so R=114.
    result = calculate({
        "B_lower": "2",
        "C_vorticity_upper": "3",
        "R0_upper": "4",
    })
    require(result["radius_integer"] == 114, "radius rounding regression")
    require(Fraction(result["local_enstrophy_lower"]) == 1,
            "local enstrophy lower bound regression")
    g = Fraction(result["gradient_L2_lower_dyadic"])
    require(g > 0 and 4 * g * g <= 2, "gradient lower bound is not outward-safe")
    # Tail constant zero: onset radius controls the result.
    zero = calculate({
        "B_lower": "7/5",
        "C_vorticity_upper": "0",
        "R0_upper": "9/2",
    })
    require(zero["radius_integer"] == 5, "zero-tail radius regression")
    # Reject non-rational floating point and nonpositive enstrophy.
    for bad in (
        {"B_lower": 1.0, "C_vorticity_upper": "1", "R0_upper": "1"},
        {"B_lower": "0", "C_vorticity_upper": "1", "R0_upper": "1"},
    ):
        try:
            calculate(bad)
        except ValueError:
            pass
        else:
            raise ValueError("invalid input was accepted")
    return result


def main() -> int:
    if len(sys.argv) == 1 or sys.argv[1] == "--self-test":
        print(json.dumps(self_test(), indent=2, sort_keys=True))
        return 0
    if len(sys.argv) != 2:
        print("usage: check_dss_explicit_local_enstrophy_radius.py [bounds.json|--self-test]",
              file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        result = calculate(data)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(json.dumps({"verified": False, "error": str(exc)}, indent=2), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
