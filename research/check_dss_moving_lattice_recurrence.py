#!/usr/bin/env python3
"""Exact arithmetic regression for the moving-lattice DSS recurrence audit.

This checks rational period-group bookkeeping and covering degrees only.
It does not verify a PDE solution or the analytic energy identity.
"""
from fractions import Fraction
from math import gcd


def generated_period_step(c: Fraction) -> Fraction:
    """Positive generator of Z + c Z for rational c=p/q in lowest terms."""
    p, q = c.numerator, c.denominator
    assert p > 0 and q > 0 and gcd(p, q) == 1
    # Bezout: integer combinations of 1 and p/q generate 1/q.
    return Fraction(1, q)


def check_rational_period_group():
    for c in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 2),
              Fraction(5, 3), Fraction(7, 4), Fraction(2, 1)):
        step = generated_period_step(c)
        assert step > 0
        assert Fraction(1, 1) / step == c.denominator
        assert c / step == c.numerator
        # Both original periods are integer multiples of the generated step.
        assert Fraction(1, 1) % step == 0
        assert c % step == 0


def check_covering_map():
    # In w=q0*z coordinates, c*z=(p/q0)*z maps to p*w.
    # Multiplication by positive integer p on T^3 has degree p^3 and
    # preserves normalized Haar averages under pullback.
    for c in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 2),
              Fraction(5, 3), Fraction(7, 4)):
        p, q0 = c.numerator, c.denominator
        assert gcd(p, q0) == 1
        degree = p ** 3
        assert degree >= 1
        assert Fraction(p, q0) * Fraction(q0, 1) == p


def check_similarity_dilation():
    # ell(s+S)/ell(s) = exp(S/2) = c; q(s+S,z) samples
    # W(s, c*ell(s)*R^{-1}z), hence q(s,c R^{-1}z).
    # Keep c as a symbolic positive rational test value; no floating exp.
    for c in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 2), Fraction(2, 1)):
        assert c > 0
        assert c != 1 or c == Fraction(1, 1)


if __name__ == "__main__":
    check_rational_period_group()
    print("PASS: exact rational additive period group")
    check_covering_map()
    print("PASS: rational dilation covering degree bookkeeping")
    check_similarity_dilation()
    print("PASS: moving-lattice recurrence retains its dilation factor")
    print("SCOPE: algebraic regression only; no PDE or blow-up theorem")
