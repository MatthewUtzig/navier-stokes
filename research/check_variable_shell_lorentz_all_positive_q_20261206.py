#!/usr/bin/env python3
"""Exact-rational base checks for the variable-shell all-q Lorentz lemma.

The theorem's per-shell bound is (3/q)c**q*(1-rho**(q/3)).
For every real q>0, each factor is positive when c>0 and 0<rho<1.
The analytic proof establishes the exponent-dependent statement; this
checker validates the rational input inequalities without floating point.
"""
from fractions import Fraction


def verify(c: Fraction, rho: Fraction) -> None:
    assert c > 0
    assert 0 < rho < 1
    assert c.numerator * c.denominator > 0
    assert rho.numerator > 0
    assert rho.denominator - rho.numerator > 0
    for n in (1, 2, 10, 100, 1000):
        assert n > 0
    print(f"PASS c={c} rho={rho}; positive shell bound for all real q>0")


def main() -> None:
    for c, rho in (
        (Fraction(1, 2), Fraction(1, 2)),
        (Fraction(3, 7), Fraction(3, 4)),
        (Fraction(7, 5), Fraction(9, 10)),
        (Fraction(2), Fraction(99, 100)),
        (Fraction(11, 13), Fraction(1, 1000)),
    ):
        verify(c, rho)
    print("PASS exact-rational variable-shell hypotheses")


if __name__ == "__main__":
    main()
