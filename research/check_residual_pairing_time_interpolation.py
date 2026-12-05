#!/usr/bin/env python3
"""Exact-rational checks for the time-interpolated residual peak criterion.

The periodic H^1 Sobolev inequality and PDE identities are analytical inputs.
This script checks the rational threshold algebra and representative examples.
"""
from fractions import Fraction as F


def theta_eff_squared(period: F, enstrophy: F, e_l2: F, eprime_l2: F) -> F:
    if period <= 0 or enstrophy <= 0:
        raise ValueError("period and integrated enstrophy must be positive")
    if e_l2 < 0 or eprime_l2 < 0:
        raise ValueError("norms must be nonnegative")
    return (period / enstrophy) ** 2 * (
        e_l2**2 / period + 2 * e_l2 * eprime_l2
    )


def residual_margin_positive(period: F, enstrophy: F, e_l2: F, eprime_l2: F) -> bool:
    return 16 * period * e_l2**2 + 32 * period**2 * e_l2 * eprime_l2 < enstrophy**2


def main() -> None:
    # A representative certificate budget: theta_eff^2 = 1/8000 < 1/16.
    p, b, e0, e1 = F(1), F(2), F(1, 100), F(1, 50)
    theta2 = theta_eff_squared(p, b, e0, e1)
    assert theta2 == F(1, 8000)
    assert theta2 < F(1, 16)
    assert residual_margin_positive(p, b, e0, e1)

    # At the exact threshold theta_eff=1/4, strict positivity is lost.
    assert theta_eff_squared(F(1), F(1), F(1, 4), F(0)) == F(1, 16)
    assert not residual_margin_positive(F(1), F(1), F(1, 4), F(0))

    # Zero residual recovers the exact-profile margin.
    assert theta_eff_squared(F(3), F(7), F(0), F(0)) == 0
    assert residual_margin_positive(F(3), F(7), F(0), F(0))

    # Periodic Sobolev inequality examples:
    # constant e=3 on P=2 saturates ||e||_inf^2 = E0^2/P.
    assert F(9) == F(18) / F(2)
    # Unit-period triangular wave: sup^2=1/4, E0^2=1/12, E1^2=1.
    # Squaring the positive remainder checks (sup^2-E0^2/P)^2 <= 4 E0^2 E1^2.
    remainder = F(1, 4) - F(1, 12)
    assert remainder**2 <= 4 * F(1, 12) * F(1)

    # Peak-floor fourth-power coefficient and exact-profile limit.
    # X_*^4 >= 11664*pi^4*nu^3*(1/4-theta_eff).
    assert F(11664) * F(1, 4) == F(2916)

    for bad in ((F(0), F(1), F(0), F(0)),
                (F(1), F(0), F(0), F(0)),
                (F(1), F(1), F(-1, 10), F(0))):
        try:
            theta_eff_squared(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid norm/period input accepted")

    print("PASS: periodic H1 interpolation examples")
    print("PASS: exact rational theta_eff threshold")
    print("PASS: strict 1/4 residual-margin criterion")
    print("PASS: zero-residual limit recovers 2916*pi^4*nu^3")
    print("SCOPE: algebraic regression only; no PDE or certificate verification")


if __name__ == "__main__":
    main()
