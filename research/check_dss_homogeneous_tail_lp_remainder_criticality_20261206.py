#!/usr/bin/env python3
"""Exact-rational checks for the two-sided DSS log-periodic shell theorem.

The analytic theorem is in DSS_HOMOGENEOUS_TAIL_LP_REMAINDER_CRITICALITY_20261206_GPT62.md.
This checker validates rational shell factors and triangle-inequality constants;
it is not a numerical proof of the functional theorem.
"""
from fractions import Fraction


def shell_mass_ratio(p: Fraction, q: Fraction, k: int) -> Fraction:
    """Return q**((3-p)*k), with q=e**L represented by rational q>1."""
    if p < 1 or q <= 1 or k < 0:
        raise ValueError("require p >= 1, q > 1, k >= 0")
    exponent = (Fraction(3) - p) * k
    if exponent.denominator != 1:
        raise ValueError("test exponent must be integral for exact rational arithmetic")
    n = exponent.numerator
    return q**n if n >= 0 else Fraction(1, q**(-n))


def lower_bound_factor(theta: Fraction, p: Fraction) -> Fraction:
    """Factor in the shell lower bound after reverse Minkowski."""
    if not (0 < theta < 1) or p < 1 or p.denominator != 1:
        raise ValueError("require 0 < theta < 1 and integral p >= 1")
    return (1 - theta) ** p.numerator


def upper_bound_factor(theta: Fraction, p: Fraction) -> Fraction:
    """Factor in the shell upper bound after the triangle inequality."""
    if not (0 < theta < 1) or p < 1 or p.denominator != 1:
        raise ValueError("require 0 < theta < 1 and integral p >= 1")
    return (1 + theta) ** p.numerator


def test_subcritical_p_shell_mass_grows():
    p, q = Fraction(2), Fraction(2)
    values = [shell_mass_ratio(p, q, k) for k in range(5)]
    assert values == [1, 2, 4, 8, 16]


def test_critical_p_shell_mass_is_constant():
    p, q = Fraction(3), Fraction(2)
    assert [shell_mass_ratio(p, q, k) for k in range(8)] == [1] * 8


def test_supercritical_p_shell_mass_decays_and_is_summable():
    p, q = Fraction(4), Fraction(2)
    values = [shell_mass_ratio(p, q, k) for k in range(5)]
    assert values == [1, Fraction(1, 2), Fraction(1, 4),
                      Fraction(1, 8), Fraction(1, 16)]
    assert sum(values, Fraction(0)) == Fraction(31, 16)
    assert sum(values, Fraction(0)) < 1 / (1 - Fraction(1, 2))


def test_two_sided_minkowski_factors():
    theta, p = Fraction(1, 4), Fraction(4)
    assert lower_bound_factor(theta, p) == Fraction(81, 256)
    assert upper_bound_factor(theta, p) == Fraction(625, 256)


if __name__ == "__main__":
    tests = [
        test_subcritical_p_shell_mass_grows,
        test_critical_p_shell_mass_is_constant,
        test_supercritical_p_shell_mass_decays_and_is_summable,
        test_two_sided_minkowski_factors,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
