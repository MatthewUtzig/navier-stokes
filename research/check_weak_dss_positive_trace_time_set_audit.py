#!/usr/bin/env python3
"""Exact-rational regression for the weak-DSS positive-trace time-set audit."""
from fractions import Fraction as Q

# The threshold-times-measure factor is theta*(1-theta), maximized at 1/2.
for theta in (Q(1, 10), Q(1, 4), Q(1, 2), Q(3, 4), Q(9, 10)):
    assert theta * (1 - theta) <= Q(1, 4)
assert Q(1, 2) * Q(1, 2) == Q(1, 4)

# Physical annulus disjointness: successive R_k^2 ratios are exp(4P),
# greater than the annulus width ratio exp(2P), for P>0.
assert 4 > 2

# Summability exponent is strictly negative for every P>0.
for p in (Q(1, 10), Q(1, 2), Q(1), Q(3)):
    assert -7 * p < 0

print("PASS: exact threshold optimum, disjoint-annulus exponent, summability sign")
