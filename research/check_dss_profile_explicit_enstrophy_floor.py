#!/usr/bin/env python3
"""Exact-rational lower bound for DSS profile enstrophy from a point witness."""
from fractions import Fraction


def rational(value, name):
    if isinstance(value, (bool, float)):
        raise ValueError(f"{name}: floats and booleans are not proof inputs")
    try:
        result = Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name}: invalid exact rational") from exc
    return result


def explicit_enstrophy_floor(a_lower, gradient_upper, sobolev_upper, period_upper):
    a = rational(a_lower, "a_lower")
    L = rational(gradient_upper, "gradient_upper")
    C = rational(sobolev_upper, "sobolev_upper")
    P = rational(period_upper, "period_upper")
    if a <= 0 or L <= 0 or C <= 0 or P <= 0:
        raise ValueError("all bounds must be strictly positive")
    return Fraction(3) * a**3 / (16 * L * C**2 * (1 + 2 * L * P))


def main():
    sample = explicit_enstrophy_floor("1/2", "3", "2", "1/4")
    expected = Fraction(3, 16) * Fraction(1, 8) / (3 * 4 * (1 + Fraction(3, 2)))
    assert sample == expected
    assert explicit_enstrophy_floor("1", "1", "1", "1") == Fraction(1, 16)
    print(f"PASS: sample certified rational floor = {sample}")
    print("PASS: exact constants and positivity checks")
    for bad in (("0", "1", "1", "1"), ("1", "0", "1", "1"),
                ("1", "1", "0", "1"), ("1", "1", "1", "0"),
                (1.0, "1", "1", "1"), (True, "1", "1", "1")):
        try:
            explicit_enstrophy_floor(*bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid input accepted: {bad!r}")
    print("PASS: nonpositive and non-exact inputs rejected")


if __name__ == "__main__":
    main()
