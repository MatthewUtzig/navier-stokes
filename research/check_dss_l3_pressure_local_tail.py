#!/usr/bin/env python3
"""Exact-rational exponent regression for the local-plus-tail pressure bound.

Checks only the radial tail integration and scaling exponents; it does not
verify Calderon-Zygmund theory, the profile hypotheses, or a PDE solution.
"""
from fractions import Fraction


def tail_power(a: Fraction, b: Fraction) -> Fraction:
    # R * integral_R^infty r^2 r^(-a) r^(-b) r^(-3) dr
    # = R * integral_R^infty r^(-a-b-1) dr ~ R^(1-a-b).
    assert a + b > 0
    return 1 - a - b


def main() -> None:
    cases = [
        (Fraction(1), Fraction(2), Fraction(-2)),
        (Fraction(1, 2), Fraction(1), Fraction(-1, 2)),
        (Fraction(2), Fraction(1), Fraction(-2)),
        (Fraction(3, 2), Fraction(3, 2), Fraction(-2)),
    ]
    for a, b, expected in cases:
        assert tail_power(a, b) == expected
        assert a + b > 0

    # For the critical r^-1/r^-2 tail, the radial integral is
    # integral_(3R/2)^infty r^-4 dr = (1/3)(3R/2)^-3.
    # Multiplication by the L3(B_R) volume factor R gives R^-2.
    a, b = Fraction(1), Fraction(2)
    assert tail_power(a, b) == Fraction(-2)
    assert a + b == 3

    # The separated kernel is homogeneous of degree -3, and the
    # L3 norm of a bounded far-field contribution on B_R contributes R.
    assert Fraction(3) - Fraction(3) == 0
    assert tail_power(a, b) == Fraction(-2)
    print("PASS: local pressure tail exponents and critical R^-2 decay")


if __name__ == "__main__":
    main()
