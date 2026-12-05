#!/usr/bin/env python3
"""Exact-rational checks for the local L2-to-L3 interpolation bridge."""
from fractions import Fraction


def main() -> None:
    period = Fraction(1)
    phase_measure = Fraction(1, 4)
    target = Fraction(2)
    sobolev_constant = Fraction(1)
    assert sobolev_constant == 1  # The normalized example has S_R^(3/2) = 1.

    # q=4 lies in the improved q>3 range. For A_n=2^(-20k), B_n=1,
    # the balanced cutoff K_n=2^(6k) gives both truncation terms 2^(-6k).
    for k in (1, 2, 5, 10):
        A_n = Fraction(1, 2 ** (20 * k))
        B_n = Fraction(1)
        q = Fraction(4)
        K_n = Fraction(2 ** (6 * k))
        expected = Fraction(1, 2 ** (6 * k))
        # Verify K^(3/2) A^(3/4) = expected using fourth powers;
        # never evaluate a non-integral Fraction exponent as a float.
        assert expected**4 == K_n**6 * A_n**3
        low_b_term = expected
        high_b_term = expected * B_n  # K^(3-q) B for q=4.
        assert low_b_term + high_b_term == 2 * expected

        theta = Fraction(3) * (q - 3) / (4 * q - 6)
        # Verify expected = A^theta by exact integer powers.
        assert expected ** theta.denominator == A_n ** theta.numerator
        # Since S_R=1, the theorem's S_R^(3/2) factor is exactly one.
        l3_error_bound = sobolev_constant * (low_b_term + high_b_term)
        bad_measure_bound = (2 / target) ** 3 * l3_error_bound
        assert bad_measure_bound < phase_measure / 2

    # q>=6 has the sharper direct-Hölder bound.
    for n in (1, 2, 5, 10):
        A_n = Fraction(1, 2 ** (4 * n))
        direct_bound = Fraction(1, 2 ** (3 * n))
        # Verify direct_bound = A_n^(3/4) without floating-point roots.
        assert direct_bound**4 == A_n**3

    # Sharpness at q=3 and below: a_n=b_n=2^n on a set of
    # measure 2^(-3n), zero elsewhere. This respects a_n<=b_n.
    for n in (1, 2, 5, 10, 20):
        spike_measure = Fraction(1, 2 ** (3 * n))
        a_height = Fraction(2 ** n)
        b_height = Fraction(2 ** n)
        l2_error_squared = a_height**2 * spike_measure
        l3_interpolation_product = a_height**3 * spike_measure
        assert l2_error_squared == Fraction(1, 2**n)
        assert l3_interpolation_product == 1
        for q in (1, 2, 3):
            h1_q_moment = b_height**q * spike_measure
            assert h1_q_moment <= 1

    print("PASS: q=4 truncation estimate decays with exponent 3/10.")
    print("PASS: Chebyshev bad-time bound leaves positive phase overlap.")
    print("PASS: direct q>=6 Hölder bound is recovered.")
    print("PASS: q<=3 spike sequence preserves L3 error despite vanishing L2.")
    print("NOTE: local Sobolev constants and PDE hypotheses remain external.")


if __name__ == "__main__":
    main()
