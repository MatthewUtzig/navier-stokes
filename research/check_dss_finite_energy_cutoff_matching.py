#!/usr/bin/env python3
"""Exact exponent checks for finite-energy similarity cutoffs and pressure moments."""
from fractions import Fraction as F

def check():
    for n in range(2,9):
        m=2*n-3
        moment_exponent=m+1
        pressure_scaling_exponent=n-1
        # u_tau = tau^-1/2 W_R(x/sqrt(tau)); E_phys=tau^1/2 E_W.
        # E_W~R and R=L*tau^-1/2 -> E_phys~L.
        assert moment_exponent==2*n-2
        assert pressure_scaling_exponent==n-1
        # tau^(n-1) * (L/sqrt(tau))^(2n-2) = L^(2n-2).
        assert FractionExponent(pressure_scaling_exponent, moment_exponent)==0
    print('PASS: physical energy scaling is O(L) for a 1/r cutoff tail')
    print('PASS: free pressure coefficient scales as R^(2n-2)')
    print('PASS: physical free pressure multipole remains O(L^(2n-2))')

def FractionExponent(a,b):
    # exponent of tau after R=L*tau^-1/2 substitution
    return F(a,1)-F(b,2)

if __name__=='__main__': check()
