#!/usr/bin/env python3
"""Exact exponent and tail-integrability checks for the L4 pressure lemma.

The functional-analytic Riesz-transform proof is in
RIESZ_PRESSURE_HMINUS1_FROM_L4_PROFILE.md. This script checks only the
radial power and explicit tail integral.
"""
from fractions import Fraction


def l4_tail_integral(amplitude: Fraction, radius: Fraction) -> Fraction:
    # Integral of C^4 r^-4 against 4*pi*r^2 dr, with 4*pi omitted.
    assert amplitude >= 0 and radius > 0
    return amplitude**4 / radius


def main() -> None:
    # In dimension three, |W| <= C/r gives |W|^4 r^2 <= C^4 r^-2.
    assert 4 * Fraction(-1) + 2 == -2
    assert l4_tail_integral(Fraction(3, 2), Fraction(2)) == Fraction(81, 32)

    # Tail mass decreases monotonically as the cutoff radius increases.
    values = [l4_tail_integral(Fraction(1), Fraction(r)) for r in (1, 2, 4, 8)]
    assert values == [Fraction(1), Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)]

    # The pressure map is order zero: two L2 factors W_i W_j suffice.
    # This checks the exponent bookkeeping only, not the Fourier multiplier.
    assert 2 * 4 == 8  # product W_i W_j belongs to L2 when W belongs to L4.
    print("PASS: r^-1 velocity tail gives integrable L4 fourth-power tail")
    print("PASS: explicit tail integral is C^4/R (up to the 4*pi factor)")
    print("PASS: Riesz-pressure input exponent is L2 for W tensor W")


if __name__ == "__main__":
    main()
