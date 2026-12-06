#!/usr/bin/env python3
"""Exact-rational monotonicity and bisection checks for anchor-budget optimizer."""
from fractions import Fraction as Q

def G(beta, c):
    a = c - beta
    if not (0 < beta < c):
        raise ValueError("beta must lie strictly inside (0,c)")
    return 2 * a**5 * (1+a)**3 / beta**6

def bracket_root(ratio, delta, steps=160):
    c = 1-delta
    target = ratio**4
    lo, hi = Q(0), c
    for _ in range(steps):
        mid = (lo+hi)/2
        if G(mid,c) > target:
            lo = mid
        else:
            hi = mid
    assert G(lo,c) >= target >= G(hi,c)
    return lo,hi

cases = [
    (Q(1),Q(1,10)), (Q(2),Q(1,5)), (Q(1,2),Q(1,4)),
    (Q(3,2),Q(1,8)), (Q(5,3),Q(1,3))
]
for ratio,delta in cases:
    c=1-delta
    grid=[c*Q(k,101) for k in range(1,101)]
    vals=[G(x,c) for x in grid]
    assert all(vals[i] > vals[i+1] for i in range(len(vals)-1))
    lo,hi=bracket_root(ratio,delta)
    assert hi-lo == c/Q(2**160)
    assert G(lo,c) >= ratio**4 >= G(hi,c)
print("PASS: G(beta) strictly decreases on rational interior samples")
print("PASS: unique root bracketed by exact rational bisection")
print("PASS: bracket width is exactly c/2^160")
print("LIMIT: optimizer tunes a conditional certificate; it is not a PDE profile")
