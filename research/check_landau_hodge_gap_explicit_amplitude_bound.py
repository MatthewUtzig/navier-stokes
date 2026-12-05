#!/usr/bin/env python3
"""Exact-rational proof regression for the Landau amplitude-dependent gap."""
from fractions import Fraction as Q

def ell(n: int) -> Q:
    return Q(16, 2*n + 1) + Q(32, 3)

def defect(n: int) -> Q:
    return Q(256, 45) * Q((n - 1) * (9*n + 7), 2*n + 1)

for n in range(2, 501):
    exact_difference = (
        Q(256) * (n - 2) * (54*n*n + 29*n - 8)
        / (Q(135) * (2*n - 1) * (2*n + 1))
    )
    assert defect(n) - Q(16, 9) * ell(n - 1) == exact_difference
    assert exact_difference >= 0
    if n >= 3:
        assert exact_difference > 0

# ell_n <= 16 for all n>=1, hence I_L <= 16 x^2/(1-x^2).
for n in range(1, 501):
    assert ell(n) <= 16
assert ell(1) == 16

# Test the resulting amplitude inequality on exact rational x values.
for x in [Q(1, 10), Q(1, 4), Q(1, 2), Q(3, 4), Q(9, 10)]:
    partial_L = sum((ell(n) * x**(2*n) for n in range(1, 79)), Q(0))
    partial_D = sum((defect(n) * x**(2*n) for n in range(2, 80)), Q(0))
    lower_D = Q(16, 9) * x*x * partial_L
    assert partial_D >= lower_D
    assert x*x >= partial_L / (16 + partial_L)
    assert partial_D / partial_L >= Q(16, 9) * partial_L / (16 + partial_L)

print("PASS: coefficientwise Hodge-gap inequality and amplitude-dependent bound.")
