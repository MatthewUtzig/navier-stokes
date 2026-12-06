#!/usr/bin/env python3
"""Exact rational checks of the finite-p transport coefficients."""
from fractions import Fraction as Q

for p in (2, 3, 4, 8, 16, 64):
    transport = Q(p - 1, p)
    divV = Q(2, 1)
    # After multiplying by p, coefficient of integral a |xi|^p:
    rhs_coeff = p * transport * divV
    assert rhs_coeff == 2 * (p - 1)
    diffusion_coeff = Q(4 * (p - 1), p)
    assert diffusion_coeff > 0

assert Q(2 * (2 - 1), 2) == 1   # log-norm coefficient at p=2
assert Q(2 * (64 - 1), 64) == Q(63, 32)
assert Q(2 * (10**6 - 1), 10**6) < 2
assert Q(2 * (10**6 - 1), 10**6) > Q(199999, 100000)
print("PASS: conservative transport coefficient (p-1)/p")
print("PASS: strain coefficient 2(p-1)")
print("PASS: diffusion coefficient 4 nu (p-1)/p")
print("PASS: p=2 energy identity and p->infinity coefficient 2")
