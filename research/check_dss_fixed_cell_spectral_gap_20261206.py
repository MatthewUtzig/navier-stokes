#!/usr/bin/env python3
"""Exact-rational regression for the fixed-cell DSS spectral-gap defect.

This checks rational comparison factors only. It is not a PDE solver,
interval-arithmetic certificate, or proof of a Navier-Stokes profile.
"""
from fractions import Fraction


def factors(period: Fraction, kappa: Fraction) -> tuple[Fraction, Fraction]:
    if period <= 0 or kappa < 0:
        raise ValueError("period must be positive and kappa nonnegative")
    universal = period / (period + 2)
    sharpened = 1 - 1 / (
        (1 + period / 2) * (1 + kappa * period / (period + 1))
    )
    return universal, sharpened


def check_strict_gain() -> None:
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
            universal, sharpened = factors(period, kappa)
            assert 0 < universal < sharpened < 1


def check_zero_gap_limit() -> None:
    for period in (Fraction(1, 100), Fraction(1, 4), Fraction(1), Fraction(10)):
        universal, sharpened = factors(period, Fraction(0))
        assert sharpened == universal


def check_monotonicity() -> None:
    period = Fraction(3, 2)
    values = [factors(period, k)[1] for k in (
        Fraction(0), Fraction(1, 100), Fraction(1, 10),
        Fraction(1), Fraction(10),
    )]
    assert values == sorted(values)
    assert len(set(values)) == len(values)


if __name__ == "__main__":
    check_strict_gain()
    print("PASS: strict positive spectral-gap recurrence improvement")
    check_zero_gap_limit()
    print("PASS: zero-gap limit recovers universal defect")
    check_monotonicity()
    print("PASS: rational defect increases monotonically with spectral gap")
    print("SCOPE: fixed-cell smooth mean-free equation only")
