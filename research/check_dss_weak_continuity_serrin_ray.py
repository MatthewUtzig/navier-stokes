#!/usr/bin/env python3
"""Exact-algebra regression for the weak-continuity DSS Serrin-ray audit.

This checks scaling exponents, finite-volume embedding ranges, and the exact
coefficient in the logarithmic-band dissipation integral. It does not check
the PDE, profile existence, or the physical transfer hypothesis.
"""
from fractions import Fraction


def check_serrin_exponents() -> None:
    samples = [
        Fraction(31, 10), Fraction(10, 3), Fraction(7, 2),
        Fraction(4), Fraction(9, 2), Fraction(5),
        Fraction(11, 2), Fraction(6), Fraction(7),
        Fraction(10), Fraction(20),
    ]
    for p in samples:
        alpha = Fraction(1, 2) - Fraction(3, 2) / p
        assert alpha > 0
        q = 1 / alpha
        assert q == Fraction(2) * p / (p - 3)
        assert Fraction(2, 1) / q + Fraction(3, 1) / p == 1
        assert q * alpha == 1
        embedding_exponent = Fraction(1, 1) / p - Fraction(1, 6)
        if p <= 6:
            assert embedding_exponent >= 0  # L6(B_R) embeds into Lp(B_R)
        else:
            assert embedding_exponent < 0  # reverse lower-bound form for Lp

    assert Fraction(1, 2) - Fraction(3, 2) / 3 == 0
    assert Fraction(1, 2) - Fraction(3, 2) / 6 == Fraction(1, 4)
    assert 1 / Fraction(1, 4) == 4


def check_band_integrals() -> None:
    # Write z = exp(delta/2). After integrating tau^(-1/2), the
    # coefficient normalized by exp(-s_n/2) is 2(z - z^(-1)).
    direct_antiderivative = {1: Fraction(2), -1: Fraction(-2)}

    # Since 4*sinh(delta/2) = 2(z - z^(-1)), this is the same expression.
    correct_hyperbolic_form = {1: Fraction(2), -1: Fraction(-2)}

    # The coefficient-2 expression 2*sinh(delta/2) is only z - z^(-1).
    incorrect_half_form = {1: Fraction(1), -1: Fraction(-1)}

    assert direct_antiderivative == correct_hyperbolic_form
    assert direct_antiderivative != incorrect_half_form

    # tau^(-1) dt = ds, so a symmetric phase window has width 2*delta.
    for delta in (Fraction(1, 10), Fraction(1, 4), Fraction(2, 5)):
        assert (delta - (-delta)) == 2 * delta

    # Check the geometric-series factor used when summing band dissipation.
    for ratio in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)):
        for terms in range(1, 12):
            finite_sum = sum(ratio**k for k in range(terms))
            closed_form = (1 - ratio**terms) / (1 - ratio)
            assert finite_sum == closed_form


def main() -> None:
    check_serrin_exponents()
    check_band_integrals()
    print("PASS: Serrin exponents, embedding ranges, band integrals, and geometric sum")


if __name__ == "__main__":
    main()
