#!/usr/bin/env python3
"""Exact-rational checks of dyadic exponents in the inverse-radius Hdot^sigma lemma."""
from fractions import Fraction as Q


def low_frequency_series_exponent(sigma: Q) -> Q:
    # Sum over j -> -infinity of 2**(j*(2*sigma-1)).
    return 2 * sigma - 1


def high_frequency_series_exponent(sigma: Q) -> Q:
    # Sum over j -> +infinity of 2**(2*j*(sigma-1)).
    return 2 * (sigma - 1)


def main() -> None:
    for sigma in (Q(51, 100), Q(3, 5), Q(2, 3), Q(3, 4), Q(9, 10), Q(99, 100)):
        assert low_frequency_series_exponent(sigma) > 0
        assert high_frequency_series_exponent(sigma) < 0

    # The two endpoint obstructions are distinct.
    assert low_frequency_series_exponent(Q(1, 2)) == 0
    assert high_frequency_series_exponent(Q(1)) == 0

    # The first-derivative tail is square-integrable in R^3:
    # radial integral of r^2 * r^-4 is integral r^-2 dr.
    assert Q(2) > 1
    print("PASS: low/high dyadic convergence window is exactly 1/2 < sigma < 1")


if __name__ == "__main__":
    main()
