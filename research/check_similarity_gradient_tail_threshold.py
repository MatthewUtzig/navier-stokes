#!/usr/bin/env python3
"""Checks for the conditional similarity-gradient tail scaling lemma."""
from fractions import Fraction
import math


def main():
    # Exact radial antiderivative at alpha=2:
    # integral_R0^(R1/sqrt(tau)) r^-2 dr = 1/R0 - sqrt(tau)/R1.
    tau = Fraction(1, 10_000)
    r0, r1, b2m = Fraction(2), Fraction(5), Fraction(3)
    root_tau = Fraction(1, 100)
    lhs = b2m / root_tau * (Fraction(1, 1) / r0 - root_tau / r1)
    rhs = b2m * (Fraction(1, 1) / (r0 * root_tau) - Fraction(1, 1) / r1)
    assert lhs == rhs

    # Exponents in the three regimes.
    assert Fraction(2) - Fraction(7, 5) == Fraction(3, 5)
    assert Fraction(2) - Fraction(3, 2) == Fraction(1, 2)
    assert Fraction(2) - Fraction(2) == 0
    assert Fraction(3, 2) < Fraction(8, 5) < 2

    # Numerically check the radial antiderivative, including the logarithmic case.
    for alpha in (0.0, 1.0, 1.5, 2.0, 2.5):
        lo, hi, n = 2.0, 7.0, 20_000
        if alpha == 1.5:
            exact = math.log(hi / lo)
        else:
            q = 3.0 - 2.0 * alpha
            exact = (hi**q - lo**q) / q
        h = (hi - lo) / n
        numerical = sum((lo + (i + 0.5) * h) ** (2 - 2 * alpha) * h
                        for i in range(n))
        assert abs(numerical - exact) <= 2e-6 * max(1.0, abs(exact))

    print("PASS: exact alpha=2 specialization")
    print("PASS: alpha=3/2 logarithmic threshold and three regimes")
    print("PASS: radial antiderivative numerical regression")
    print("LIMIT: conditional scaling only; no profile or blow-up theorem")


if __name__ == "__main__":
    main()
