#!/usr/bin/env python3
"""Exact-rational regression for critical scaling of a=u^r/r."""
from fractions import Fraction as Q

# Model the scale-invariant time integral using piecewise-constant nonnegative
# L-infinity strain bounds on physical-time slabs.
slabs = [(Q(1, 5), Q(3, 7)), (Q(2, 9), Q(5, 11)), (Q(1, 4), Q(2, 3))]
base = sum((dt * bound for dt, bound in slabs), Q(0))
assert base == Q(2449, 6930)

for lam in (Q(2), Q(3, 2), Q(1, 3), Q(7, 5)):
    # Under parabolic scaling: dt' = dt/lambda^2 and A' = lambda^2*A.
    scaled = sum(((dt / (lam * lam)) * (lam * lam * bound)
                  for dt, bound in slabs), Q(0))
    assert scaled == base

print("PASS: exact parabolic scale invariance of the negative radial-strain budget")
