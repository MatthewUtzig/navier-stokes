#!/usr/bin/env python3
"""Exact rational check of the matched leading cutoff-energy coefficients.

This verifies the one-dimensional cutoff integration identity only. It does
not verify any Navier--Stokes profile or asymptotic hypothesis.
"""
from fractions import Fraction

# Quintic transition chi(z) = 1 - 10 z^3 + 15 z^4 - 6 z^5, z in [0, 1].
chi = [1, 0, 0, -10, 15, -6]
square = [
    sum(chi[i] * chi[k - i] for i in range(len(chi))
        if 0 <= k - i < len(chi))
    for k in range(2 * len(chi) - 1)
]
transition_integral = sum(
    (Fraction(c, k + 1) for k, c in enumerate(square)), Fraction()
)
energy_coefficient = Fraction(1) + transition_integral
dilation_coefficient = -energy_coefficient

assert energy_coefficient == Fraction(643, 462)
assert dilation_coefficient == Fraction(-643, 462)
assert energy_coefficient + dilation_coefficient == 0

print(f"energy coefficient:   {energy_coefficient}")
print(f"dilation coefficient: {dilation_coefficient}")
print(f"combined coefficient: {energy_coefficient + dilation_coefficient}")
