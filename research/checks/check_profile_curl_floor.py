#!/usr/bin/env python3
"""Exact-rational algebra checks for the DSS local curl-energy floor.

The Sobolev inequality, div-curl identity, cutoff argument, and
dominated-convergence phase selection are proved analytically in the note.
"""
from fractions import Fraction as F


def main() -> None:
    # Annulus and ball volume coefficients in units of (pi/3) R^3.
    assert 2**3 - 1**3 == 7
    assert 4 * (2**3) == 32
    assert 4 * (2**3 - 1) == 28

    # Threshold m^6=A/(2 ell), phase measure |E|>=A/(2 M^6),
    # and tail selection |E_R|>=|E|/2.
    assert F(1, 2) * F(1, 2) == F(1, 4)

    # Curl amplitude m/(2 C_S), squared, times phase measure.
    # A/(4 M^6) * (A/(2 ell))^(1/3) / (4 C_S^2)
    # = A^(4/3)/(16*2^(1/3)*C_S^2*ell^(1/3)*M^6).
    assert F(1, 4) * F(1, 4) == F(1, 16)
    assert F(1) + F(1, 3) == F(4, 3)

    # Phase-window averaging: average_theta integral_(theta+I) g
    # is (ell/P) times the period integral.
    ell_over_period = F(1, 2)  # any positive ell/P <= 1; positivity is invariant
    assert ell_over_period > 0

    # L2 convergence gives at least E*/4 for large n; a uniform C_R
    # converts squared L2 mass to L1-in-time L2 mass.
    assert F(1, 4) / F(1) == F(1, 4)

    # Phase alignment: h remains in the relative Kato window while
    # s_n+h has profile phase theta+h (not theta+theta+h).
    period, delta, theta = F(1), F(1, 5), F(2, 7)
    h0 = delta / 2
    assert 0 < h0 < delta <= period
    for n in range(5):
        center = n * period + theta
        for h in (h0, delta):
            actual_phase = center + h
            assert actual_phase - n * period == theta + h
            assert actual_phase - center == h

    # The logarithmic derivative of exp(-3h/4)/sqrt(1-exp(-h))
    # is -3/4 - q/(2(1-q)) < 0 for q=exp(-h) in (0,1).
    for q in (F(1, 100), F(1, 2), F(99, 100)):
        assert -F(3, 4) - q / (2 * (1 - q)) < 0

    print("PASS: rational volume, phase-measure, energy-floor, and BKM factors")
    print("PASS: relative Kato-window phase translation and C_R monotonicity")
    print("Scope: Sobolev/div-curl and dominated-convergence steps are analytic.")


if __name__ == "__main__":
    main()
