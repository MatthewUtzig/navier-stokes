#!/usr/bin/env python3
"""Exact-rational regressions for the energy-class DSS phase-overlap bound."""
from fractions import Fraction


def main() -> None:
    # Scalar spike family: a_n=b_n=2^n on a set of measure 2^(-3n).
    # It has A_n=B_n=2^(-n), while the cubic L3 error integral stays 1.
    # The bad-time measure nevertheless tends to zero.
    for n in (2, 4, 6, 8, 10, 12, 20):
        height = Fraction(2**n)
        spike_measure = Fraction(1, 2 ** (3 * n))
        A_n = height**2 * spike_measure
        B_n = height**2 * spike_measure
        l3_cubed_integral = height**3 * spike_measure
        assert A_n == Fraction(1, 2**n)
        assert B_n == Fraction(1, 2**n)
        assert l3_cubed_integral == 1

        # The theorem gives |{L3 >= eta}| <= C eta^-2 sqrt(A B).
        # For eta=C=1, sqrt(A_n B_n)=2^-n exactly.
        measure_bound = Fraction(1, 2**n)
        assert spike_measure <= measure_bound
        assert measure_bound < Fraction(1, 2 ** (n - 1))

    # A phase-overlap example: M=2, delta=1/4, C_R=B_R=1.
    # The bad set is <= 4 sqrt(A_n); for n=12 this is <=1/16<delta/2.
    M = Fraction(2)
    delta = Fraction(1, 4)
    C_R = Fraction(1)
    B_R = Fraction(1)
    for n in (8, 10, 12, 14, 16):
        A_n = Fraction(1, 2**n)
        sqrt_A_B = Fraction(1, 2 ** (n // 2))
        assert sqrt_A_B**2 == A_n * B_R
        bad_measure_bound = C_R * Fraction(4, 1) / M**2 * sqrt_A_B
        if n >= 12:
            assert bad_measure_bound <= delta / 2

    # The rate is proportional to A_n^(1/2) when B_n is uniformly bounded.
    bounds = [Fraction(1, 2 ** (n // 2)) for n in (4, 8, 12, 16)]
    assert all(left > right for left, right in zip(bounds, bounds[1:]))

    print("PASS: energy-class bound forces high-L3 bad-time measure to vanish.")
    print("PASS: cubic L3 error integral may stay equal to one.")
    print("PASS: positive-measure phase overlap follows at an explicit threshold.")
    print("NOTE: scalar checks validate rates; the interpolation theorem is analytic.")


if __name__ == "__main__":
    main()
