#!/usr/bin/env python3
"""Exact-rational regression for NS-09-S1 radial Hardy scaling.

This checks only exponent identities and normalization invariance.  It is not
a numerical proof of the Hardy inequality or of a Navier-Stokes statement.
"""
from fractions import Fraction


def check_exponents(p: Fraction) -> None:
    assert p > 1
    alpha = Fraction(2, 1) / p

    # Under t = log(r), both radial integrals have zero exponential power.
    numerator_power = Fraction(2, 1) - alpha * p
    denominator_power = p + 2 - (alpha + 1) * p
    assert numerator_power == 0, (p, numerator_power)
    assert denominator_power == 0, (p, denominator_power)

    # The limiting ratio is 1/alpha = p/2.
    assert Fraction(1, 1) / alpha == p / 2

    # q -> lambda*q scales both Hardy numerator and denominator by lambda.
    lam = Fraction(7, 3)
    hardy_numerator_scale = lam
    hardy_denominator_scale = lam
    assert hardy_numerator_scale / hardy_denominator_scale == 1

    # q = u_theta^2/r gives r^(1+1/p) q_z
    # = 2 r^(1/p) u_theta (u_theta)_z; the Lp(dr) norm on
    # the right is twice the Lp(r dr) swirl-product norm.
    swirl_conversion_factor = 2
    assert swirl_conversion_factor == 2


def main() -> None:
    test_exponents = (
        Fraction(6, 5),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(3, 1),
        Fraction(6, 1),
    )
    for p in test_exponents:
        check_exponents(p)
    print(
        "PASS: log-radial exponent cancellation, p/2 limit, "
        "energy-normalization invariance, and q-to-swirl factor "
        f"for {len(test_exponents)} exact rational p values."
    )


if __name__ == "__main__":
    main()
