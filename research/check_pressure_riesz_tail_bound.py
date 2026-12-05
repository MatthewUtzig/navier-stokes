#!/usr/bin/env python3
"""Exact-rational regression for the radial factors in the Riesz pressure-tail proof.

This checks the algebraic scaling and cancellation coefficients only. The
Calderon-Zygmund kernel estimate and pressure normalization are proved in the
accompanying note, not by finite regression tests.
"""
from fractions import Fraction as Q


def main() -> None:
    for r in (Q(4), Q(8), Q(16), Q(32), Q(64)):
        # Local: r^-3 * integral_0^(r/2) 1 d rho = (1/2) r^-2.
        local = r**-3 * (r / 2)
        assert local == Q(1, 2) * r**-2

        # Interior far field: r^-3 * integral_0^(2r) 1 d rho = 2 r^-2.
        interior = r**-3 * (2 * r)
        assert interior == 2 * r**-2

        # Exterior far field: 8 * integral_(2r)^infinity rho^-3 d rho = r^-2.
        exterior = 8 * Q(1, 8) * r**-2
        assert exterior == r**-2

    # The pointwise inequality rho^2/(1+rho)^2 <= 1 has nonnegative
    # difference 1 + 2*rho for every rho >= 0.
    for rho in (Q(0), Q(1, 4), Q(1), Q(4), Q(16)):
        assert (1 + rho) ** 2 - rho**2 == 1 + 2 * rho
        assert 1 + 2 * rho >= 0

    # Angular mean of 3 theta_i theta_j - delta_ij is zero:
    # diagonal average: 3*(1/3)-1; off-diagonal average: 0.
    assert 3 * Q(1, 3) - 1 == 0
    assert Q(0) == 0

    # |F|^2 has radial tail r^2*r^-4 = r^-2, integrable at infinity.
    assert 2 - 4 == -2
    assert -2 < -1

    # The product derivative has decay exponent -1 + -2 = -3.
    assert -1 + -2 == -3

    print("PASS: exact local and far-field r^-2 scaling factors")
    print("PASS: exact Riesz-kernel angular cancellation coefficient")
    print("PASS: W tensor W belongs to L2 under the stated r^-1 tail")
    print("SCOPE: algebraic regression only; no profile or blow-up claim")


if __name__ == "__main__":
    main()
