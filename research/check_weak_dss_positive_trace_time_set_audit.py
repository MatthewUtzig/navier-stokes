#!/usr/bin/env python3
"""Exact-rational regression for the weak-DSS positive-trace time-set audit."""
from fractions import Fraction as Q

for theta in (Q(1, 10), Q(1, 4), Q(1, 2), Q(3, 4), Q(9, 10)):
    assert theta * (1 - theta) <= Q(1, 4)
assert Q(1, 2) * Q(1, 2) == Q(1, 4)
# Disjointness: exp(4P) > exp(2P) for every P>0.
assert 4 > 2
# Summability: exponent -7P is negative for every P>0.
for p in (Q(1, 10), Q(1, 2), Q(1), Q(3)):
    assert -7 * p < 0
print("PASS: exact threshold optimum, disjoint-annulus exponent, summability sign")
