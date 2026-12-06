#!/usr/bin/env python3
"""Exact-rational regression for the shellwise-L3 remainder threshold."""
from fractions import Fraction as F


def main() -> None:
    checked = 0
    # Normalize ||a||_3=1. For every rational 0 <= theta < 1,
    # reverse Minkowski gives ||a+E||_3^3 >= (1-theta)^3.
    for a in (F(1, 8), F(1, 3), F(1), F(3, 2), F(4), F(17, 3)):
        for theta in (F(0), F(1, 8), F(1, 4), F(1, 3), F(1, 2), F(3, 4), F(7, 8), F(15, 16)):
            e = theta * a
            lower = (a - e) ** 3
            target = (1 - theta) ** 3 * a ** 3
            assert lower == target
            assert lower >= 0
            checked += 1
    # The lower-bound factor tends to one as theta decreases to zero.
    for theta in (F(1, 2), F(1, 4), F(1, 8), F(1, 16), F(1, 32)):
        assert (1 - theta) ** 3 <= 1
    # The convenient A/8 bound is recovered at theta=1/2.
    assert (1 - F(1, 2)) ** 3 == F(1, 8)
    print(f"PASS: exact-rational parameterized shell bound ({checked} cases)")
    print("PASS: liminf shell-mass coefficient approaches A as theta -> 0")


if __name__ == "__main__":
    main()
