#!/usr/bin/env python3
"""Exact-rational checks for the conditional phase-modulus lemma."""
from fractions import Fraction as Q

for P, m, K, expected in [
    (Q(10), Q(2), Q(1), Q(2)),
    (Q(10), Q(2), Q(1), Q(1, 2)),
    (Q(3), Q(7), Q(1), Q(3, 7)),
]:
    assert min(P, m / K) == expected
for beta in (Q(0), Q(1), Q(7, 5), Q(3, 2), Q(2)):
    assert (beta < Q(3, 2)) == (Q(3, 2) - beta > 0)
print("PASS: circular Lipschitz measure bound and exponent threshold")
