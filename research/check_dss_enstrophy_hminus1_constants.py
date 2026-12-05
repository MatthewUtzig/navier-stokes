#!/usr/bin/env python3
"""Exact-rational checks for the radial integrals in the DSS H^-1 bound."""
from fractions import Fraction
from math import factorial


def radial_beta_integral(a: int, b: int) -> Fraction:
    if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, int) or not isinstance(b, int):
        raise ValueError("integer exponents required")
    if a < 0 or b <= a + 1:
        raise ValueError("integral must be finite with nonnegative numerator exponent")
    return Fraction(factorial(a) * factorial(b - a - 2), factorial(b - 1))


def main() -> int:
    checks = {
        (2, 4): Fraction(1, 3),
        (2, 6): Fraction(1, 30),
        (4, 6): Fraction(1, 5),
    }
    for (a, b), expected in checks.items():
        actual = radial_beta_integral(a, b)
        if actual != expected:
            raise AssertionError(f"r^{a}/(1+r)^{b}: {actual} != {expected}")
        print(f"PASS: integral r^{a}/(1+r)^{b} = {actual}")
    try:
        radial_beta_integral(2, 3)
    except ValueError:
        print("PASS: divergent radial integral rejected")
    else:
        raise AssertionError("divergent radial integral was accepted")
    print("PASS: all exact-rational radial integral checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
