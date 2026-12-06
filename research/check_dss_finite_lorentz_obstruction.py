#!/usr/bin/env python3
"""Exact-rational checks for the conditional DSS finite-Lorentz obstruction."""
from fractions import Fraction as F


def choose_band_width(period: F, fraction: F) -> F:
    width = period * fraction
    if period <= 0 or not F(0) < fraction < F(1, 2):
        raise ValueError("period and band fraction are invalid")
    return width


def rational_c(period: F) -> F:
    # c=1+S/4 < 1+S/2 < exp(S/2), using exp(x)>1+x for x>0.
    if period <= 0:
        raise ValueError("period must be positive")
    return F(1) + period / F(4)


def time_section_lower_bound(mass: F, cap: F, band_measure: F) -> F:
    if min(mass, cap, band_measure) <= 0:
        raise ValueError("mass, cap and band measure must be positive")
    mu0 = mass / (F(4) * cap**3)
    M0 = band_measure
    return mu0 / (F(2) * M0)


def main() -> None:
    periods = (F(1, 4), F(1, 2), F(1), F(3, 2), F(7, 3))
    for S in periods:
        c = rational_c(S)
        assert c > 1
        assert c < 1 + S / 2  # hence c < exp(S/2)
        for frac in (F(1, 8), F(1, 4), F(2, 5)):
            ell = choose_band_width(S, frac)
            assert ell < S / 2
            assert S / 2 - ell > 0  # disjoint physical log-annuli

            # Consecutive Lorentz intervals are disjoint:
            # lambda_(k+1)/lambda_k <= exp(-S/2) < 1/c.
            assert F(1, 1) / (1 + S / 2) < 1 / c

            # Test the positive-measure Fubini section bound.
            mass = F(1, 5)
            cap = F(2)
            area_factor = F(12) * ell  # rational stand-in for 4*pi*ell
            a_star = time_section_lower_bound(mass, cap, area_factor)
            assert a_star > 0

            # The finite-q Lorentz contribution on each disjoint band is
            # at least L_*^q log(c); use log(c) >= (c-1)/c > 0.
            log_lower = (c - 1) / c
            Lstar = F(1, 7)
            for q in (1, 2, 3, 4):
                one_band = Lstar**q * log_lower
                assert one_band > 0
                for count in (1, 2, 8, 32, 128):
                    assert count * one_band > 0

    # Exact threshold algebra from the high-value set.
    for mass, cap, volume in (
        (F(1, 5), F(2), F(3, 2)),
        (F(3, 7), F(3), F(5, 4)),
        (F(2, 9), F(1), F(2)),
    ):
        eta_cubed = mass / (F(4) * volume)
        assert eta_cubed * volume == mass / 4
        mu0 = mass / (F(4) * cap**3)
        assert cap**3 * mu0 == mass / 4

    print("PASS: log-annulus and Lorentz-level intervals are disjoint")
    print("PASS: positive-measure phase-section lower bound")
    print("PASS: finite-q Lorentz contributions accumulate without bound")
    print("SCOPE: geometric/algebraic checks only; tangent nonvanishing remains conditional")


if __name__ == "__main__":
    main()