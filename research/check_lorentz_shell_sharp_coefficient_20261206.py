#!/usr/bin/env python3
"""Exact-rational regression for the sharp critical Lorentz shell coefficient."""
from fractions import Fraction as F


def verify(rho: F, q: F) -> F:
    if not (0 < rho < 1) or q <= 0:
        raise ValueError("require 0 < rho < 1 and q > 0")
    alpha = q / 3
    coefficient = min(F(1), F(3) / q)
    rhs = 1 - min(alpha, F(1)) * (1 - rho)
    # rho**alpha <= rhs, checked exactly without floating point.
    assert rhs > 0
    assert rhs ** alpha.denominator >= rho ** alpha.numerator
    assert F(3) / q * min(alpha, F(1)) == coefficient
    return coefficient * (1 - rho)


def check() -> None:
    rhos = (F(1, 10**9), F(1, 2), F(3, 4), F(99, 100),
            F(999999, 1000000), F(10**9 - 1, 10**9))
    qs = (F(1, 10000), F(1, 10), F(1), F(3), F(7, 3),
          F(9, 2), F(17, 5), F(100, 7), F(1000))
    count = 0
    for rho in rhos:
        for q in qs:
            assert verify(rho, q) > 0
            count += 1
    for rho, q in ((F(0), F(1)), (F(1), F(1)),
                   (F(1, 2), F(0)), (F(1, 2), F(-1))):
        try:
            verify(rho, q)
        except ValueError:
            pass
        else:
            raise AssertionError((rho, q))
    print(f"PASS {count} exact-rational cases; invalid inputs rejected")


if __name__ == "__main__":
    check()
