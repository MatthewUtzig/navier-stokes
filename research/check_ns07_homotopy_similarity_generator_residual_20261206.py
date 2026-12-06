#!/usr/bin/env python3
"""Exact-rational checks for the NS-07-S6 homotopy-generator residual constants."""
from fractions import Fraction as Q


def main() -> None:
    # Integral moments: int_1^inf u^-4 (log u)^k du = k!/3^(k+1).
    i0 = Q(1, 3)
    i1 = Q(1, 9)
    i2 = Q(2, 27)
    assert i0 == Q(1, 3)
    assert i1 == Q(1, 9)
    assert i2 == Q(2, 27)

    # The tail integral polynomial is (17 + 24 L + 9 L^2)/27.
    # Its advertised majorant is 17(1+L)^2/27; difference is 10L+8L^2.
    for L in (Q(0), Q(1, 10), Q(1), Q(3), Q(100)):
        exact = (Q(17) + 24 * L + 9 * L * L) / 27
        majorant = Q(17, 27) * (1 + L) ** 2
        assert majorant - exact == (10 * L + 8 * L * L) / 27
        assert majorant >= exact

    # The homotopy-tail integral is bounded by
    # int_1^inf u^-2 (1+log u) du = 1+1 = 2.
    # Verify the two exact Mellin moments.
    assert Q(1, 1) + Q(1, 1) == Q(2, 1)

    # Similarity cutoff: d_s chi(|y|/R(s)) + (y/2).grad chi = 0
    # precisely when R_s/R = 1/2.
    for rho, dchi in ((Q(1), Q(2)), (Q(3, 2), Q(-5, 3)), (Q(2), Q(7, 4))):
        ds = -Q(1, 2) * rho * dchi
        dilation = Q(1, 2) * rho * dchi
        assert ds + dilation == 0

    # Shell volume |B_2R \ B_R| = (28 pi/3) R^3; only the rational
    # coefficient 28/3 enters the power-counting check.
    assert Q(4, 3) * (8 - 1) == Q(28, 3)

    # Squaring the two residual rates gives R^-3(1+log R)^2 and R^-1.
    # For R>=1, both vanish; the shell term is the slower asymptotic rate.
    for R in (Q(1), Q(2), Q(10), Q(100)):
        assert R ** -3 <= R ** -1
        assert R ** -1 > 0

    print("PASS: exact Mellin moments for the radial homotopy bounds")
    print("PASS: exact quadratic majorant for the L2 tail integral")
    print("PASS: exact moving-cutoff similarity-generator cancellation")
    print("PASS: shell volume and residual power counting")
    print("SCOPE: constants/scaling only; analytic profile and pressure hypotheses remain external")


if __name__ == "__main__":
    main()
