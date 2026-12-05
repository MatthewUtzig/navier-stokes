#!/usr/bin/env python3
"""Exact-rational checks for the quantitative 1/r-to-L3 tail lemma.

This checks algebraic constants and radial exponents only; it does not verify
the characteristic expansion, profile coefficient, tracking, or PDE.
"""
from fractions import Fraction as F


def radius_threshold(a0: F, remainder_c: F, r0: F) -> F:
    if a0 <= 0 or remainder_c < 0 or r0 <= 0:
        raise ValueError("a0 and r0 must be positive; C must be nonnegative")
    return max(r0, 2 * remainder_c / a0)


def check_remainder_dominance() -> int:
    cases = (
        (F(2, 3), F(5, 4), F(3, 2)),
        (F(3, 5), F(1, 7), F(4)),
        (F(7, 8), F(9, 5), F(1, 3)),
        (F(1, 10), F(2), F(1)),
    )
    for a0, c, r0 in cases:
        rstar = radius_threshold(a0, c, r0)
        assert rstar >= r0
        assert c / rstar <= a0 / 2
        # For every r >= R*, C/r^2 <= a0/(2r).
    return len(cases)


def check_logarithmic_radius() -> int:
    cases = (
        (F(1, 2), F(1, 3), F(1)),
        (F(2, 3), F(1, 8), F(3, 2)),
        (F(3, 5), F(2, 7), F(5)),
        (F(7, 9), F(1, 4), F(2, 3)),
    )
    for a0, sigma, target in cases:
        if a0 <= 0 or sigma <= 0 or target <= 0:
            raise AssertionError("all tail, cap, and target parameters are positive")
        log_ratio = 64 * target**3 / (a0**3 * sigma)
        cubic_lower_bound = (a0**3 * sigma / 8) * log_ratio
        assert cubic_lower_bound == 8 * target**3
        assert cubic_lower_bound == (2 * target) ** 3
    return len(cases)


def check_tail_exponent_threshold() -> int:
    cases = (
        (F(1, 2), F(1, 1)),   # power divergence
        (F(3, 4), F(1, 1)),   # power divergence
        (F(1, 1), F(-1, 1)),  # logarithmic borderline
        (F(4, 3), F(-2, 1)),  # integrable tail
        (F(2, 1), F(-4, 1)),  # integrable tail
    )
    for beta, expected_sign in cases:
        exponent = 2 - 3 * beta
        if beta < 1:
            assert exponent > -1
            assert expected_sign > 0
        elif beta == 1:
            assert exponent == -1
            assert expected_sign == -1
        else:
            assert exponent < -1
            assert expected_sign < 0
    return len(cases)


def main() -> None:
    count = (
        check_remainder_dominance()
        + check_logarithmic_radius()
        + check_tail_exponent_threshold()
    )
    print(
        "PASS: exact Fraction checks for "
        f"{count} tail-dominance, logarithmic-radius, and exponent cases."
    )


if __name__ == "__main__":
    main()
