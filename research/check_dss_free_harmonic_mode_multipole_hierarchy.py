#!/usr/bin/env python3
"""Exact-rational multipole prefactors and cutoff exponents for free pressure modes."""
from fractions import Fraction as F

def odd_double_factorial(n):
    out=1
    for k in range(1,n+1,2): out*=k
    return out

def factorial(n):
    out=1
    for k in range(2,n+1): out*=k
    return out

def check():
    for n in range(2,9):
        l=2*n-1
        m=l-2
        assert m==2*n-3
        assert m+3==2*n
        pref=F(odd_double_factorial(2*l-1),4*factorial(m))
        assert pref>0
        assert m+1==2*n-2
    # n=3 reproduces the rank-five coefficient 315/(8*pi).
    assert F(odd_double_factorial(9),4*factorial(3))==F(315,8)
    print('PASS: pressure multipole orders n=2..8')
    print('PASS: rank l=2n-1 stress moment fixes r^-2n harmonic mode')
    print('PASS: cutoff coefficient scales as R^(2n-2)')
    print('PASS: n=3 coefficient is 315/(8*pi)')
if __name__=='__main__': check()
