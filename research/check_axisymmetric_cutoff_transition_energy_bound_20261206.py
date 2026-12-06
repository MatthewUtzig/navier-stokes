#!/usr/bin/env python3
"""Exact-rational algebra checks for the energy-controlled cutoff transition."""
from fractions import Fraction as F


def chi(t: F) -> F:
    return 1 - 3 * t * t + 2 * t * t * t


def chip(t: F) -> F:
    return -6 * t * (1 - t)


def main() -> None:
    # Exact factorization proves 0 <= chi <= 1 on [0,1].
    for k in range(101):
        t = F(k, 100)
        assert chi(t) == (1 - t) ** 2 * (1 + 2 * t)
        assert F(0) <= chi(t) <= F(1)

    # (2t-1)^2 >= 0 implies t(1-t) <= 1/4, hence |chi'| <= 3/2.
    assert (2 * F(1, 2) - 1) ** 2 == 0
    for k in range(101):
        t = F(k, 100)
        assert (2 * t - 1) ** 2 >= 0
        assert abs(chip(t)) <= F(3, 2)
    assert chip(F(1, 2)) == F(-3, 2)

    # For y=r/R in [1,2], R^2 |q_R'|/r^3
    # <= 2 chi/y^2 + |chi'|/y <= 2 + 3/2 = 7/2.
    for k in range(101):
        y = 1 + F(k, 100)
        t = y - 1
        normalized = abs(2 * y * chi(t) + y * y * chip(t)) / (y ** 3)
        assert normalized <= F(7, 2)

    # At y=3/2, the transition coefficient is negative:
    # q_R'/R = 2*y*chi + y^2*chi' = -15/8.
    y, t = F(3, 2), F(1, 2)
    assert 2 * y * chi(t) + y * y * chip(t) == F(-15, 8)

    print("PASS: exact cutoff factorization and 0 <= chi <= 1")
    print("PASS: exact derivative bound |chi'| <= 3/2")
    print("PASS: scale-normalized transition coefficient <= 7/2")
    print("PASS: explicit negative transition witness = -15/8")
    print("LIMIT: this is a weighted energy estimate, not a closed PDE argument")


if __name__ == "__main__":
    main()
