#!/usr/bin/env python3
"""Exact-rational regression for the shellwise-L3 remainder threshold."""
from fractions import Fraction as F


def main() -> None:
    checked = 0
    # Write A=a^3 and epsilon=e, with 0 <= e <= a/2.
    for a in (F(1, 8), F(1, 3), F(1), F(3, 2), F(4), F(17, 3)):
        for ratio in (F(0), F(1, 8), F(1, 4), F(1, 3), F(1, 2)):
            e = ratio * a
            lower = (a - e) ** 3
            target = a ** 3 / 8
            assert lower >= target, (a, e, lower, target)
            checked += 1
    # Equality at the endpoint e=a/2 is sharp for this norm argument.
    for a in (F(1, 7), F(2, 5), F(9, 4)):
        assert (a - a / 2) ** 3 == a ** 3 / 8
    print(f"PASS: exact-rational reverse-Minkowski shell threshold ({checked} cases)")
    print("PASS: A/8 shell lower bound is sharp at ||E||_3=A^(1/3)/2")


if __name__ == "__main__":
    main()
