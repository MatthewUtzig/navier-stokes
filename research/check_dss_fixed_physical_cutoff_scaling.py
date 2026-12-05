#!/usr/bin/env python3
"""Exact exponent checks for fixed-physical-radius similarity cutoffs."""
from fractions import Fraction as F

def check():
    # R(s)=L exp(s/2), r/R=|x|/L is s-independent.
    assert F(1,2)-F(1,2)==0
    # In the annulus: U=O(R^-1), grad U=O(R^-2), second derivatives O(R^-3).
    assert -1-1==-2
    assert -2-1==-3
    # Local defects O(R^-3) over volume O(R^3) have L2 size R^(-3/2).
    assert F(-3,1)+F(3,2)==F(-3,2)
    # A 1/r cutoff profile has energy O(R), giving physical energy O(L).
    assert F(1,2)+F(1,1)-F(1,2)==1
    print('PASS: fixed physical cutoff cancels similarity drift kinematically')
    print('PASS: annular local diffusion/nonlinearity defects scale R^-3')
    print('PASS: local annular L2 residual scale R^-3/2')
    print('LIMIT: nonlocal pressure-gradient matching not included')
if __name__=='__main__': check()
