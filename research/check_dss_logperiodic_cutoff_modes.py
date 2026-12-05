#!/usr/bin/env python3
"""Exact-rational checks for log-periodic DSS tail/cutoff identities.

This verifies algebraic mode relations only. It does not validate the
far-field estimates, pressure normalization, or existence of a profile.
"""
from fractions import Fraction as F


def divergence_residual(g, gp, psi):
    # F_r = g psi; F_T = (g + g')/2 * grad_S psi; Delta_S psi = -2 psi.
    h = (g + gp) / 2
    return (g + gp) * psi - 2 * h * psi


def pressure_multiplier(ell, k):
    # lambda = 2 - ell(ell+1) - k^2 - 3 i k, stored as (real, imag).
    return (F(2 - ell * (ell + 1)) - k * k, -3 * k)


def main():
    divergence_checks = 0
    for g in (F(-3, 2), F(-1), F(0), F(2, 3), F(5, 4)):
        for gp in (F(-2), F(-1, 3), F(0), F(4, 5)):
            for psi in (F(-1), F(-1, 2), F(0), F(2, 3), F(1)):
                assert divergence_residual(g, gp, psi) == 0
                divergence_checks += 1

    # T(r^-1 F(log r - s/2)) = 0: the coefficients of F' are
    # -1/2 from d_s and +1/2 from the similarity drift.
    transport_checks = 0
    for fp in (F(-7, 3), F(-1), F(0), F(2, 5), F(3)):
        ds_coefficient = -fp / 2
        drift_coefficient = fp / 2
        assert ds_coefficient + drift_coefficient == 0
        transport_checks += 1

    # The only real-frequency zero of the pressure multiplier is
    # (ell,n)=(1,0); nonzero k has nonzero imaginary part.
    resonance_checks = 0
    zeros = []
    for ell in range(9):
        for k in (F(-3), F(-2), F(-1), F(0), F(1), F(2), F(3)):
            lam = pressure_multiplier(ell, k)
            if lam == (F(0), F(0)):
                zeros.append((ell, k))
            resonance_checks += 1
    assert zeros == [(1, F(0))]

    print(
        "PASS: "
        f"{divergence_checks} exact-rational angular divergence cases, "
        f"{transport_checks} transport cancellations, "
        f"{resonance_checks} pressure-mode checks; "
        "only resonance is ell=1, k=0."
    )


if __name__ == "__main__":
    main()
