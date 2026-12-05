#!/usr/bin/env python3
"""Exact-rational cutoff radius from the Alpoge-Buckmaster stability bounds."""

from __future__ import annotations

from fractions import Fraction
import json
import sys
from typing import Any


def _positive_fraction(value: Any, name: str) -> Fraction:
    if isinstance(value, (bool, float)):
        raise ValueError(f"{name} must be supplied as an exact positive rational")
    try:
        result = value if isinstance(value, Fraction) else Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} must be a positive rational") from exc
    if result <= 0:
        raise ValueError(f"{name} must be positive")
    return result


def ceil_fraction(value: Fraction) -> int:
    """Return the least integer greater than or equal to a rational."""
    return -((-value.numerator) // value.denominator)


def derive_threshold(
    c_right_inverse: Any,
    c_profile_lower: Any,
    c_nonlinear: Any,
    c_cutoff: Any,
) -> dict[str, Fraction | int]:
    """Compute the exact stability radius from four positive rational bounds.

    Inputs are C_R, c_*, C_nl (the Lemma 4.7 bilinear constant), and
    C_cut (the Lemma 5.1 homogeneous-H1 cutoff constant).
    """
    c_r = _positive_fraction(c_right_inverse, "C_R")
    c_star = _positive_fraction(c_profile_lower, "c_*")
    c_nl = _positive_fraction(c_nonlinear, "C_nl")
    c_cut = _positive_fraction(c_cutoff, "C_cut")

    epsilon_1 = Fraction(1, 8) / c_nl
    epsilon_0 = min(
        epsilon_1 / (c_r * c_r),
        c_star / (4 * c_r),
    )

    radius_squared_threshold = (2 * c_cut / epsilon_0) ** 2
    radius_min = max(1, ceil_fraction(radius_squared_threshold))

    # Verify the two stability conditions exactly.
    assert c_r * c_r * epsilon_0 <= epsilon_1
    assert 4 * c_r * epsilon_0 <= c_star

    # C_cut / sqrt(r) <= epsilon_0 / 2, checked without sqrt/float.
    cutoff_error_squared = (c_cut * c_cut) / radius_min
    target_error_squared = (epsilon_0 * epsilon_0) / 4
    assert cutoff_error_squared <= target_error_squared

    # The integer radius is minimal among positive integers (with r >= 1).
    if radius_min > 1:
        assert Fraction(radius_min - 1) < radius_squared_threshold

    return {
        "epsilon_1": epsilon_1,
        "epsilon_0": epsilon_0,
        "radius_squared_threshold": radius_squared_threshold,
        "radius_min": radius_min,
        "cutoff_error_squared_upper": cutoff_error_squared,
        "target_error_squared": target_error_squared,
        "profile_lower_constant": c_star,
        "blowup_lower_constant": c_star / 2,
    }


def _fraction_json(value: Fraction | int) -> str | int:
    return str(value) if isinstance(value, Fraction) else value


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(
            "usage: python3 -B research/dss_stability_radius_bridge.py "
            "C_R c_star C_nl C_cut",
            file=sys.stderr,
        )
        return 2
    try:
        result = derive_threshold(*argv[1:])
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({key: _fraction_json(value) for key, value in result.items()}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
