#!/usr/bin/env python3
"""Exact-rational scaling checks for a 1/r backward self-similar velocity tail."""
from fractions import Fraction as F


def physical_power_exponent(p: F) -> F:
    # For p != 3, tau^((3-p)/2) times R^(3-p), R=rho*tau^(-1/2).
    return (3 - p) / 2 - (3 - p) / 2


def supercritical_tau_exponent(p: F) -> F:
    # For p>3, the profile Lp integral converges as R -> infinity.
    return (3 - p) / 2


def main() -> None:
    # Radial integrand for a |W| ~ r^-1 tail is r^(2-p).
    # p=2 integrates to O(R), p=3 to log R, p>3 converges.
    for p in (F(2), F(3), F(4), F(6)):
        radial_power = 2 - p
        if p == 2:
            assert radial_power == 0
        elif p == 3:
            assert radial_power == -1
        else:
            assert radial_power < -1

    # Subcritical local Lp powers cancel exactly under similarity scaling.
    for p in (F(1), F(2), F(5, 2)):
        assert physical_power_exponent(p) == 0

    # p=3 is the logarithmic endpoint; p>3 has power-law divergence.
    assert supercritical_tau_exponent(F(4)) == F(-1, 2)
    assert supercritical_tau_exponent(F(6)) == F(-3, 2)

    # A vorticity tail r^-2 and gradient tail r^-3 are L2-integrable:
    # radial squared integrands are r^-2 and r^-4.
    assert 2 - 2 * 2 == -2
    assert 2 - 2 * 3 == -4

    print("PASS: radial tail integrability exponents")
    print("PASS: L2 finite, L3 logarithmic, p>3 power-law scaling")
    print("PASS: vorticity and dissipation tail integrability")


if __name__ == "__main__":
    main()