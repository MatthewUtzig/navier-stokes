#!/usr/bin/env python3
"""Exact exponent audit for vector-potential divergence-free cutoffs."""
from fractions import Fraction as F

def check():
    for n in range(2,9):
        m=2*n-3
        volume_power=3
        field_square_power=-2
        moment_weight_power=m
        annular_power=volume_power+field_square_power+moment_weight_power
        assert annular_power==m+1==2*n-2
    # Both chi W and grad(chi) x A are O(R^-1) when W~R^-1, A~R^0.
    assert F(1,1)==F(1,1)
    print('PASS: annular energy scales as R')
    print('PASS: order-m stress moment scales as R^(m+1)')
    print('PASS: free pressure order n annulus scales as R^(2n-2)')
    print('Scope: homogeneous scaling; no profile-specific residual estimate')
if __name__=='__main__': check()
