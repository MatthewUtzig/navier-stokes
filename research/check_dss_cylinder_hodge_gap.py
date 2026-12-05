#!/usr/bin/env python3
"""Exact-rational mode checks for the sharp 4/3 cylinder Hodge gap.

Checks the poloidal Fourier-mode ratio and toroidal ratio derived from
vector spherical harmonics. This verifies the algebraic inequality, not
the PDE tangent-convergence hypothesis.
"""
from fractions import Fraction as F


def poloidal_ratio(l: int, k2: F) -> F:
    a = l * (l + 1)
    return ((a + k2) ** 2 + k2) / (a + 1 + k2)


def factored_gap(l: int, k2: F) -> F:
    a = l * (l + 1)
    return (
        (a - 2) * (3 * a + 2) + (6 * a - 1) * k2 + 3 * k2**2
    ) / (3 * (a + 1 + k2))


def toroidal_ratio(l: int, k2: F) -> F:
    return F(l * (l + 1)) + k2


def main() -> None:
    frequencies_squared = (
        F(0), F(1, 100), F(1, 16), F(1, 4), F(1), F(4), F(25)
    )
    for l in range(1, 13):
        for k2 in frequencies_squared:
            ratio = poloidal_ratio(l, k2)
            assert ratio >= F(4, 3)
            assert ratio - F(4, 3) == factored_gap(l, k2)
            assert toroidal_ratio(l, k2) >= F(4, 3)
    assert poloidal_ratio(1, F(0)) == F(4, 3)
    print("cylinder Hodge mode inequalities: exact-rational checks passed")


if __name__ == "__main__":
    main()
