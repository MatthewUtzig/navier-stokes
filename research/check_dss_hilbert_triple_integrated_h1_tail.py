#!/usr/bin/env python3
"""Exact rational check of the high-frequency tail lemma's constants/scaling."""
from fractions import Fraction

def delta(a: Fraction, m: Fraction, n: int) -> Fraction:
    return a / (2 * m * n)

def lower_energy(a: Fraction, m: Fraction, n: int) -> Fraction:
    # delta * N^2 * (a/2)^2
    return delta(a, m, n) * n*n * (a/2)**2

def bound_rhs(m: Fraction, k: Fraction, n: int) -> Fraction:
    return Fraction(8) * m * k / n

def main():
    cases = [
        (Fraction(1), Fraction(2), Fraction(3), 4),
        (Fraction(3, 2), Fraction(5), Fraction(7, 3), 8),
        (Fraction(2, 5), Fraction(11, 4), Fraction(13, 6), 16),
    ]
    for a,m,k,n in cases:
        # If K is at least the energy forced by a pulse of amplitude a,
        # then the theorem's rearranged inequality is exactly a^3 <= 8MK/N.
        forced = lower_energy(a,m,n)
        assert forced == Fraction(n*a**3, 8*m)
        assert a**3 <= bound_rhs(m, forced, n)
    print("PASS: exact rational verification of delta and N*a^3/(8M) constant.")
    print("Scope: algebraic proof audit only; no Navier-Stokes PDE estimate.")

if __name__ == "__main__":
    main()
