#!/usr/bin/env python3
"""Exact rational audit of the dyadic-band H^-1 time-modulus estimate."""
from fractions import Fraction

def delta(a: Fraction, m: Fraction, n: int) -> Fraction:
    return a / (4*m*n)

def forced_energy(a: Fraction, m: Fraction, n: int) -> Fraction:
    # delta * N^2 * (a/4)^2 = N*a^3/(64*M)
    return delta(a,m,n) * n*n * (a/4)**2

def main():
    cases=[
        (Fraction(1),Fraction(2),Fraction(3),4),
        (Fraction(3,2),Fraction(5),Fraction(7,3),8),
        (Fraction(2,5),Fraction(11,4),Fraction(13,6),16),
    ]
    for a,m,k,n in cases:
        assert forced_energy(a,m,n)==Fraction(n*a**3,64*m)
        # The one-band implication a^3 <= 64 M K_j/N is exact at equality.
        assert a**3 <= Fraction(64)*m*forced_energy(a,m,n)/n
    # Dyadic inverse-square sum: sum_{j>=0}(2^j N0)^-2 = 4/(3 N0^2).
    partial=sum((Fraction(1,4**j) for j in range(12)),Fraction(0))
    assert partial < Fraction(4,3)
    assert Fraction(4,3)-partial == Fraction(1,3*4**11)
    print("PASS: exact rational one-band constant and dyadic Holder factor.")
    print("Scope: abstract spectral inequality only; no PDE estimate.")

if __name__=="__main__":
    main()
