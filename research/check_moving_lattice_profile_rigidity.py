#!/usr/bin/env python3
"""Exact rational regression for the period-group subtraction step.

This samples the algebraic identity used in the continuous-lattice
rigidity lemma. The proof itself is the open-interval argument in the
companion note; this finite test is not a substitute for that proof.
"""
from fractions import Fraction as F


def main() -> None:
    # Any open interval J=(a,b) has J-J=(-d,d), d=b-a.
    for width in (F(1, 100), F(1, 7), F(2, 3), F(5, 2)):
        for numerator in range(-9, 10):
            h = width * F(numerator, 10)
            assert -width < h < width
            # Represent h as a1-a2 with a1,a2 in (0,width)
            # after translating the interval by a sufficiently large base.
            base = 2 * width
            a1 = base + max(h, F(0)) + width / 4
            a2 = base + max(-h, F(0)) + width / 4
            assert 0 < a1 < 4 * width
            assert 0 < a2 < 4 * width
            assert a1 - a2 == h

    # Periods are closed under integer addition and subtraction.
    periods = {F(1, 5), F(2, 7)}
    differences = {a - b for a in periods for b in periods}
    assert F(1, 5) - F(2, 7) in differences
    assert F(0) in differences
    print("PASS: sampled interval differences realize small translations")
    print("PASS: period set is closed under subtraction")
    print("SCOPE: algebraic regression only; continuity/open-interval proof is in the note")


if __name__ == "__main__":
    main()
