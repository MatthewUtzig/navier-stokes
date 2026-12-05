#!/usr/bin/env python3
"""Exact rational checks for the minimal contamination threshold (MC)."""
from fractions import Fraction


def main() -> None:
    # The profile phase interval has length ell. A late-window bad set
    # strictly smaller than ell leaves a positive-measure good subset.
    cases = [
        (Fraction(1, 2), Fraction(1, 4)),
        (Fraction(2, 3), Fraction(1, 3)),
        (Fraction(7, 8), Fraction(5, 8)),
    ]
    for ell, bad in cases:
        assert ell > 0
        assert 0 <= bad < ell
        margin = ell - bad
        assert margin > 0

    # If the limsup of the worst late-window bad measure is < ell,
    # a strict margin exists eventually.
    for ell, limsup_bound, epsilon_margin in [
        (Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)),
        (Fraction(3, 4), Fraction(1, 2), Fraction(1, 8)),
        (Fraction(5, 6), Fraction(2, 3), Fraction(1, 12)),
    ]:
        assert 0 <= limsup_bound < ell
        assert 0 < epsilon_margin <= ell - limsup_bound

    # Triangle inequality: 3M/2 profile lower bound less M/2 error
    # leaves a strict M lower bound.
    for M in (Fraction(1), Fraction(3, 2), Fraction(11, 7)):
        assert Fraction(3, 2) * M - Fraction(1, 2) * M == M

    print("PASS: strict contamination margin and residual L3 threshold.")
    print("NOTE: existence of the phase interval and (MC) are analytic inputs.")


if __name__ == "__main__":
    main()
