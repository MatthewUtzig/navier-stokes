#!/usr/bin/env python3
"""Exact exponent and endpoint regression for the sharpened phase-tail lemma."""
from fractions import Fraction

def exponent(alpha: Fraction) -> Fraction:
    assert 0 < alpha <= 1
    return Fraction(2) * alpha / (Fraction(2) * alpha + 1)

def check():
    for alpha in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        e = exponent(alpha)
        old = alpha / (alpha + 1)
        assert e > old
        assert e < 1
        print(f"alpha={alpha}: improved exponent={e}, old exponent={old}")
    # Verify the power rearrangement symbolically using rational exponents:
    # E >= (a/2) * (sqrt(a)/(8L))^(1/alpha)
    # implies a <= [2 E (8L)^(1/alpha)]^(2alpha/(2alpha+1)).
    for alpha in (Fraction(1, 4), Fraction(1, 2), Fraction(1)):
        assert (1 + Fraction(1, 2) / alpha) * exponent(alpha) == 1
    print("PASS: exact rational exponent and rearrangement checks")

if __name__ == "__main__":
    check()
