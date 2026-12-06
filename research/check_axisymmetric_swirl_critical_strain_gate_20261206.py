#!/usr/bin/env python3
"""Exact algebra/scaling checks for the finite-p critical strain gate."""
from fractions import Fraction as F

# Sobolev/Hölder exponent matching in dimension five:
# (5/2)' = 5/3 and || |xi|^(p/2) ||_(10/3)^2 = ||xi||_(5p/3)^p.
assert F(1, 1) / F(5, 2) + F(1, 1) / F(5, 3) == 1
for p in (2, 3, 4, 8, 16, 32, 64):
    assert F(1, 1) / F(5, 2) + F(1, 1) / F(5, 3) == 1
    # Critical absorption: 2 C5^2 A <= 2 nu/p leaves
    # at least half of the diffusion coefficient 4 nu/p.
    nu, C5 = F(1), F(1)
    A = nu / (p * C5**2)
    production = 2 * (p - 1) * C5**2 * A
    diffusion = 4 * nu * (p - 1) / p
    assert production <= diffusion / 2
    residual = diffusion - production
    assert residual >= 2 * nu * (p - 1) / p

# NS scaling: a -> lambda^2 a and dX -> lambda^-5 dX;
# the L^(5/2) norm is invariant.
for lam in (F(1, 10), F(1, 2), F(2), F(10)):
    scaling_power = 2 - F(5, 1) / F(5, 2)
    assert scaling_power == 0

print("PASS: five-dimensional Sobolev/Hölder exponents match")
print("PASS: threshold nu/(p*C5^2) leaves at least half the diffusion")
print("PASS: the negative-strain L^(5/2)(R^5) gate is NS-scale invariant")
print("LIMIT: this checker verifies algebra and scaling, not PDE propagation")
