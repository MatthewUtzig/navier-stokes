#!/usr/bin/env python3
"""Exact-rational checks for the L6 weighted mild fixed-point note.

Kernel finiteness and the PDE estimates are proved analytically in the
companion note; this script checks only the rational integral bounds,
scaling exponents, and contraction arithmetic.
"""
from fractions import Fraction as F


def main() -> None:
    # Rational enclosures used for the time-split integrals.
    assert F(2) < F(5, 4) ** 4       # 2^(1/4) < 5/4
    assert F(8) < F(7, 4) ** 4       # 2^(3/4) < 7/4
    assert F(2) > F(8, 7) ** 4       # 2^(1/4) > 8/7

    # Early-time gradient and Hessian integral coefficients are < 1.
    assert 4 * (F(5, 4) - 1) == 1
    assert F(4, 3) * (F(7, 4) - 1) == 1

    # L3 -> L6 Oseen-kernel scaling exponents for D^k P div, k=0,1,2.
    expected = (F(3, 4), F(5, 4), F(7, 4))
    for k, exponent in enumerate(expected):
        assert F(k + 1, 2) + F(1, 4) == exponent
        # Oseen derivative tail |x|^(-3-(k+1)) is L^(6/5)-integrable.
        assert F(3 + k + 1) * F(6, 5) > 3

    # The heat-flow Hessian estimate uses sqrt(11) < 4.
    assert 11 < 16

    # With rho=1/(32*C_B*M), the radius-8M ball maps into 6M,
    # and the fixed-point Lipschitz constant is at most 1/2.
    map_bound_over_M = F(4) + F(1, 32) * 64
    lipschitz = 2 * F(1, 32) * 8
    assert map_bound_over_M == 6 and map_bound_over_M <= 8
    assert lipschitz == F(1, 2)

    print("PASS: rational time-integral, kernel-scaling, and contraction checks")
    print("Scope: analytic Oseen-kernel and mild-solution estimates remain in the note.")


if __name__ == "__main__":
    main()
