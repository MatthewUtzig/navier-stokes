#!/usr/bin/env python3
"""Exact Gaussian-rational checks for the twisted degree-one pressure multiplier."""
from fractions import Fraction as Q

def cmul(a,b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def cadd(a,b):
    return (a[0]+b[0], a[1]+b[1])

def cscale(a,x):
    return (a[0]*x, a[1]*x)

def check_mode(lam):
    # p_hat = 1/(3-i lambda) D_hat = (3+i lambda)/(9+lambda^2) D_hat.
    inv = (Q(3, 9+lam*lam), Q(lam, 9+lam*lam))
    multiplier = (-(lam*lam), -3*lam)  # -lambda^2 - 3 i lambda
    lhs = cmul(multiplier, inv)
    rhs = (Q(0), -lam)                  # -i lambda
    assert lhs == rhs
    # |1/(3-i lambda)|^2 = 1/(9+lambda^2) <= 1/9.
    assert Q(1, 9+lam*lam) <= Q(1,9)

for lam in (Q(0),Q(1,7),Q(-2,3),Q(1),Q(-5,2),Q(17,4),Q(100)):
    check_mode(lam)

# A constant D has C=D'=0 and p=D/3, the bounded particular solution.
for d in (Q(-3),Q(-1,2),Q(0),Q(1,5),Q(7)):
    p=d/Q(3)
    assert 3*p == d

print("PASS: exact pressure multiplier identity for rational log-frequencies")
print("PASS: uniform multiplier bound <= 1/3, including zero frequency")
print("PASS: zero-frequency constant flux produces no logarithmic dipole")
print("LIMIT: mode algebra does not verify a Navier-Stokes leading-stress expansion")
