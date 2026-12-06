#!/usr/bin/env python3
"""Exact rational check of one-band constants and dyadic tail summation."""
from fractions import Fraction

def delta(a,m,n):
    return a*a/(16*n*n*m*m)

def energy_forced(a,m,n):
    return delta(a,m,n)*n*n*(a/4)**2

def main():
    cases=[
        (Fraction(1),Fraction(2),Fraction(3),4),
        (Fraction(3,2),Fraction(5),Fraction(7,3),8),
        (Fraction(2,5),Fraction(11,4),Fraction(13,6),16),
    ]
    for a,m,k,n in cases:
        assert energy_forced(a,m,n)==a**4/(256*m*m)
        assert a*a<=16*m*energy_forced(a,m,n)**Fraction(1,2)
        long_interval=Fraction(1,2)*n*n*(a/4)**2
        assert long_interval==n*n*a*a/32
    # Exact dyadic frequency sum bound: sum_{j>=J} N_j^-2 <= 4/(3 N_J^2).
    partial=sum((Fraction(1,4**j) for j in range(20)),Fraction(0))
    assert partial < Fraction(4,3)
    assert Fraction(4,3)-partial==Fraction(1,3*4**19)
    print("PASS: exact rational one-band short/long interval constants and dyadic factor.")
    print("Scope: abstract Hilbert-triple inequality only; no PDE/profile verification.")

if __name__=="__main__":
    main()
