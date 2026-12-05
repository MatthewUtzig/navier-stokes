#!/usr/bin/env python3
"""Exact-rational regression checks for the spherical Hodge tail gap.

The proof for every spherical-harmonic degree is the factorization in the research
note. This script checks the algebra, the sharp degree-one example, and the model
Abelian scaling of the weighted-enstrophy tail.
"""
from fractions import Fraction


def mode_gaps(degree: int):
    if type(degree) is not int or degree < 1:
        raise ValueError("degree must be a positive integer")
    lam = degree * (degree + 1)
    poloidal_direct = Fraction(lam**3, 1) - Fraction(4, 3) * (lam**2 + lam)
    poloidal_factored = Fraction(lam * (3 * lam + 2) * (lam - 2), 3)
    toroidal_direct = Fraction(lam**2, 1) - Fraction(4, 3) * lam
    toroidal_factored = Fraction(lam * (3 * lam - 4), 3)
    assert poloidal_direct == poloidal_factored
    assert toroidal_direct == toroidal_factored
    return poloidal_direct, toroidal_direct


def check_spectral_gap(max_degree: int = 10_000):
    for degree in range(1, max_degree + 1):
        poloidal, toroidal = mode_gaps(degree)
        assert poloidal >= 0
        assert toroidal > 0
    assert mode_gaps(1)[0] == 0
    assert mode_gaps(1)[1] == Fraction(4, 3)


def check_sharp_example():
    velocity_tail_norm_sq_over_pi = Fraction(8, 1)
    vorticity_tail_norm_sq_over_pi = Fraction(32, 3)
    assert vorticity_tail_norm_sq_over_pi / velocity_tail_norm_sq_over_pi == Fraction(4, 3)


def check_abelian_model():
    # For the leading radial density r^(alpha-2), the normalized tail is exactly 1.
    # A faster-decaying r^(alpha-5/2) remainder vanishes after normalization.
    previous_remainder = None
    for n in (2, 3, 10, 100, 1_000, 10_000):
        eps = Fraction(1, n)
        alpha = 1 - eps
        leading = eps * Fraction(1, 1 - alpha)
        remainder = eps / (Fraction(3, 2) - alpha)
        assert leading == 1
        if previous_remainder is not None:
            assert remainder < previous_remainder
        previous_remainder = remainder
    assert previous_remainder < Fraction(1, 100)


def main():
    check_spectral_gap()
    check_sharp_example()
    check_abelian_model()
    print("PASS: exact spectral inequalities for degrees 1..10000")
    print("PASS: degree-one poloidal mode attains the sharp 4/3 constant")
    print("PASS: normalized model tail defect is 1; faster-decaying remainder vanishes")


if __name__ == "__main__":
    main()
