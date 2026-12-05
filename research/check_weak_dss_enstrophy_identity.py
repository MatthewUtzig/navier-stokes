#!/usr/bin/env python3
"""Exact exponent audit for the weak-DSS enstrophy cutoff argument.

This checks interpolation and Hölder exponent bookkeeping only. It is not
a PDE, chain-rule, cutoff-limit, or Lean verifier.
"""
from fractions import Fraction as F

# L-infinity_s L2_y intersect L2_s L6_y -> L4_s L3_y.
assert F(1, 3) == F(1, 2) * F(1, 2) + F(1, 2) * F(1, 6)
assert F(1, 4) == F(1, 2) * F(0, 1) + F(1, 2) * F(1, 2)

# The same intersection -> L8_s L(12/5)_y.
assert F(5, 12) == F(3, 4) * F(1, 2) + F(1, 4) * F(1, 6)
assert F(1, 8) == F(3, 4) * F(0, 1) + F(1, 4) * F(1, 2)

# Space-time products: finite P converts reciprocal time sums <= 1 to L1.
assert 3 * F(1, 3) == 1
assert 1 - 3 * F(1, 4) == F(1, 4)  # G * Omega^2
assert F(1, 6) + 2 * F(5, 12) == 1
assert 1 - 2 * F(1, 8) == F(3, 4)  # W * Omega^2

# Transport pairing W * grad(Omega) * Omega.
assert F(1, 6) + F(1, 2) + F(1, 3) == 1
assert 1 - F(1, 2) - F(1, 4) == F(1, 4)

# Curl of the velocity dilation contributes Omega + (1/2)y.grad(Omega).
# Its integrated coefficient is 1 - (1/2)*(3/2) = 1/4.
assert F(1, 1) - F(1, 2) * F(3, 2) == F(1, 4)

print("PASS: interpolation, finite-period Hölder, and dilation exponents are exact")
print("LIMIT: no PDE identity, chain rule, cutoff convergence, or Lean proof checked")
