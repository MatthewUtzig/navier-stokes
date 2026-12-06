#!/usr/bin/env python3
"""Exact-rational regressions for the fixed-cell DSS Poincare refinement.

This checks rational consequences of the analytic mean/fluctuation energy
estimate. It is not a PDE solver or a blow-up proof.
"""
from fractions import Fraction as F


def energy_envelope(T: F, alpha: F, gamma: F) -> F:
    assert T > 0 and 0 <= alpha <= 1 and gamma >= 0
    return alpha / (1 + T) + (1 - alpha) / (1 + (1 + gamma) * T)


def check_envelope_and_monotonicity():
    periods = (F(1, 100), F(1, 4), F(1), F(3), F(10))
    gammas = (F(0), F(1, 10), F(1), F(10))
    alphas = (F(0), F(1, 4), F(1, 2), F(1))
    for T in periods:
        for gamma in gammas:
            values = [energy_envelope(T, alpha, gamma) for alpha in alphas]
            assert all(F(0) < u < 1 for u in values)
            # Increasing the mean fraction removes dissipative fluctuation mass.
            assert values == sorted(values)
            # Positive viscosity/Poincare damping improves the pure similarity bound
            # whenever a nonzero mean-zero component is present.
            if gamma > 0:
                assert energy_envelope(T, F(0), gamma) < F(1, 1) / (1 + T)


def check_exact_rational_defect_witnesses():
    # U <= (1-c)^2 certifies delta/||q(0)|| >= c.
    cases = (
        (F(1), F(0), F(1), F(2, 5)),
        (F(1), F(0), F(2), F(9, 20)),
        (F(2), F(0), F(1), F(1, 2)),
        (F(1), F(1, 2), F(1), F(1, 5)),
    )
    for T, alpha, gamma, c in cases:
        U = energy_envelope(T, alpha, gamma)
        assert 0 <= c <= 1
        assert U <= (1 - c) ** 2


def check_limits_and_degeneracies():
    T = F(3, 2)
    # No fluctuation: the viscous spectral-gap gain correctly disappears.
    assert energy_envelope(T, F(1), F(100)) == F(1, 1) / (1 + T)
    # Pure fluctuation: increasing gamma strictly reduces the energy envelope.
    assert energy_envelope(T, F(0), F(2)) < energy_envelope(T, F(0), F(1))
    # The envelope is affine and increasing in alpha.
    low = energy_envelope(T, F(0), F(1))
    mid = energy_envelope(T, F(1, 2), F(1))
    high = energy_envelope(T, F(1), F(1))
    assert low < mid < high


if __name__ == "__main__":
    check_envelope_and_monotonicity()
    print("PASS: rational two-mode energy envelope and monotonicity")
    check_exact_rational_defect_witnesses()
    print("PASS: exact-rational recurrence-defect witnesses")
    check_limits_and_degeneracies()
    print("PASS: mean-only and fluctuation-only limiting cases")
    print("SCOPE: smooth fixed-cell periodic pullback equation only")
    print("LIMIT: no implication that whole-space DSS profiles induce this model")
