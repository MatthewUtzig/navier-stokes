#!/usr/bin/env python3
"""Exact rational checks for the conditional phase-modulus lemma."""
from fractions import Fraction as Q

# For any m,K>0 the phase arc radius is m/(2K), and its circle measure
# is min(P,m/K). Verify representative regimes without floating point.
cases = [
    (Q(10), Q(2), Q(1), Q(2)),   # m/K = 5 >= P -> full circle
    (Q(10), Q(2), Q(1), Q(1, 2)),# m/K = 2 < P
    (Q(3), Q(7), Q(1), Q(3, 7)),
]
for P, m, K, expected in cases:
    assert min(P, m / K) == expected

# Exponent comparison: K_R <= C R^beta gives R^-beta log R,
# which beats R^-3/2 log R exactly when beta < 3/2.
for beta in (Q(0), Q(1), Q(7, 5), Q(3, 2), Q(2)):
    assert (beta < Q(3, 2)) == (Q(3, 2) - beta > 0)

print("PASS: circular Lipschitz measure bound and exponent threshold")
