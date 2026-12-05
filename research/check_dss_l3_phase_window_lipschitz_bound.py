#!/usr/bin/env python3
"""Exact-rational regression for the DSS phase-window measure budget.

This checks only the scalar inequalities used in the conditional lemma.
It does not verify a Navier--Stokes profile, its derivative bound, or tracking.
"""
from fractions import Fraction


def phase_radius(period: Fraction, M: Fraction, lipschitz: Fraction) -> Fraction:
    assert period > 0 and M > 0 and lipschitz >= 0
    cap = period / 4
    if lipschitz == 0:
        return cap
    return min(cap, M / (4 * lipschitz))


def verify_case(period: Fraction, M: Fraction, lipschitz: Fraction) -> None:
    delta = phase_radius(period, M, lipschitz)
    assert 0 < delta <= period / 4
    variation = lipschitz * delta
    assert variation <= M / 4
    # Starting above 2M, the Lipschitz estimate leaves a strict 7M/4 floor.
    assert 2 * M - variation >= Fraction(7, 4) * M
    ell = 2 * delta
    budget = (M**3 / 8) * ell
    # Any strictly smaller cubic-error integral leaves a positive-measure good set.
    for factor in (Fraction(1, 2), Fraction(3, 4), Fraction(999, 1000)):
        error_integral = factor * budget
        bad_measure = (2 / M) ** 3 * error_integral
        assert bad_measure < ell
        assert ell - bad_measure > 0


def main() -> None:
    cases = [
        (Fraction(1), Fraction(1), Fraction(0)),
        (Fraction(2), Fraction(3), Fraction(1, 2)),
        (Fraction(1, 10), Fraction(7, 3), Fraction(100)),
        (Fraction(8), Fraction(1, 100), Fraction(1, 1000)),
        (Fraction(5), Fraction(11), Fraction(10**6)),
    ]
    for case in cases:
        verify_case(*case)
    print(f"PASS: {len(cases)} exact-rational phase-window and measure-budget cases")


if __name__ == "__main__":
    main()
