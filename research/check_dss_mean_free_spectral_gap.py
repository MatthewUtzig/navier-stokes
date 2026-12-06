#!/usr/bin/env python3
"""Exact-rational regressions for the mean-free fixed-cell DSS contraction.

These checks verify the rational comparison factors and their strict gain.
The analytic spectral-gap estimate is proved in the accompanying Markdown;
this script is not a PDE proof or a numerical evaluation of exp().
"""
from fractions import Fraction


def rational_bounds(period: Fraction, kappa: Fraction) -> tuple[Fraction, Fraction]:
    assert period > 0 and kappa > 0
    universal = period / (period + 2)
    sharpened = 1 - 1 / (
        (1 + period / 2) * (1 + kappa * period / (period + 1))
    )
    return universal, sharpened


def check_strict_gain():
    periods = (
        Fraction(1, 1000), Fraction(1, 100), Fraction(1, 4),
        Fraction(1), Fraction(3), Fraction(10),
    )
    kappas = (
        Fraction(1, 10000), Fraction(1, 100), Fraction(1, 2),
        Fraction(1), Fraction(10), Fraction(100),
    )
    for period in periods:
        for kappa in kappas:
            universal, sharpened = rational_bounds(period, kappa)
            assert 0 < universal < sharpened < 1


def check_zero_spectral_gain_limit():
    for period in (Fraction(1, 100), Fraction(1, 4), Fraction(1), Fraction(10)):
        at_zero = 1 - 1 / (1 + period / 2)
        assert at_zero == period / (period + 2)


def check_monotonicity_in_kappa():
    period = Fraction(3, 2)
    values = [rational_bounds(period, k)[1] for k in
              (Fraction(1, 100), Fraction(1, 10), Fraction(1), Fraction(10))]
    assert values == sorted(values)
    assert len(set(values)) == len(values)


if __name__ == "__main__":
    check_strict_gain()
    print("PASS: positive mean-free spectral-gap improvement")
    check_zero_spectral_gain_limit()
    print("PASS: zero-gap limit recovers universal recurrence defect")
    check_monotonicity_in_kappa()
    print("PASS: sharpened rational defect increases with spectral gap")
    print("SCOPE: conditional smooth mean-free fixed-cell equation only")
    print("LIMIT: no bridge to R^3 DSS profiles or blow-up is established")
