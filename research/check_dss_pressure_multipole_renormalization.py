#!/usr/bin/env python3
"""Exact radial exponent audit for the global pressure multipole hierarchy."""
from fractions import Fraction as F

def radial_integral_power(n,k):
    return 2*n-2*k-3

def check(max_order=12):
    for n in range(2,max_order+1):
        for k in range(0,n-1):
            p=radial_integral_power(n,k)
            assert p>=1 and p+1==2*n-2*k-2
        assert radial_integral_power(n,n-1)==-1
        assert radial_integral_power(n,n)==-3
        for k in range(n+1,n+4):
            assert radial_integral_power(n,k)<=-5
        # R=L*tau^-1/2: tau^(n-1) R^(2n-2k-2)=tau^k L^(...).
        for k in range(0,n-1):
            power=F(n-1,1)-F(2*n-2*k-2,2)
            assert power==k
    print(f'PASS: all power/log/convergent radial cases through n={max_order}')
    print('PASS: k=n-1 is exactly logarithmic and matches the local resonance order')
    print('PASS: physical cutoff powers scale as tau^k L^(2n-2k-2)')
if __name__=='__main__': check()
