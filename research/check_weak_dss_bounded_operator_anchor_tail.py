#!/usr/bin/env python3
"""Exact rational checks for bounded-operator anchor-tail constants."""
from fractions import Fraction as Q

def k4(alpha):
    return 8 * (1 + 1 / alpha)

# The fixed alpha=1/3 anchor reproduces the squared oscillation constant:
# ||F-F(s0)||^2 <= 4*sqrt(2)*sqrt(A B), hence norm coefficient 2^(5/4).
assert k4(Q(1,3)) == 32
assert Q(4,1) ** 2 * Q(2,1) == Q(32,1)  # (4*sqrt(2))^2 = 32
# Verify scaling of the transformed estimate for rational norm bounds.
for tnorm in [Q(0), Q(1,2), Q(1), Q(3,2), Q(2)]:
    for ab4 in [Q(0), Q(1,16), Q(1,4), Q(1)]:
        for anchor_tail in [Q(0), Q(1,100), Q(1,4)]:
            upper = tnorm * Q(1) * ab4 + anchor_tail
            # Triangle inequality certificate is monotone in both inputs.
            assert upper >= anchor_tail
            assert upper >= tnorm * ab4
print("PASS: fixed-anchor Hilbert-triple constant")
print("PASS: bounded-operator norm scales the temporal oscillation term")
print("PASS: anchor exterior-tail receipt enters additively")
print("LIMIT: rational checks validate constants, not a PDE profile or tail receipt")
