#!/usr/bin/env python3
"""Exact scaling and Hölder-exponent checks for the energy-class pressure gauge lemma."""
from fractions import Fraction as Q

# For eta_R=R^-3 eta((y-y0)/R), an L^p norm of a derivative of order k
# scales as R^(-3-k+3/p).
def scale(p, k):
    return -3-k+Q(3,1)/p

assert scale(Q(6,5),0) == Q(-1,2)       # time derivative / zeroth order
assert scale(Q(2),0) == Q(-3,2)         # eta_R itself in L2, not used
assert scale(Q(2),0)+1 == Q(-1,2)      # y*eta_R in L2
assert scale(Q(6,5),2) == Q(-5,2)      # viscosity
assert scale(Q(3,2),1) == Q(-2)        # div F
assert scale(Q(3),0) == Q(-2)          # canonical pressure gradient
# Hölder conjugacies: 6/5 with 6; 2 with 2; 3/2 with 3.
assert Q(5,6)+Q(1,6) == 1
assert Q(1,2)+Q(1,2) == 1
assert Q(2,3)+Q(1,3) == 1
# Sobolev product exponents: L6 * L2 -> L(3/2), W^2 in L3.
assert Q(1,6)+Q(1,2) == Q(2,3)
assert 2*Q(1,6) == Q(1,3)
print("PASS: all five radial-average decay exponents are negative")
print("PASS: Hölder conjugacies and Sobolev product exponents")
print("LIMIT: scaling checks do not establish a weak-DSS profile")
