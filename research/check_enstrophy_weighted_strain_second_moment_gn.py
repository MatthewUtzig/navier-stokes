#!/usr/bin/env python3
"""Exact exponent checks for the enstrophy-weighted strain L4 estimate."""
from fractions import Fraction as F

# In R^3, interpolation L^4 between L^2 and L^6 gives
# ||f||_4 <= C ||f||_2^(1/4) ||grad f||_2^(3/4).
assert F(1, 4) == F(1, 4) * F(1, 2) + F(3, 4) * F(1, 6)
assert F(1, 4) + F(3, 4) == 1

# Squaring the L4 estimate for omega and the CZ-controlled strain,
# then multiplying, gives B_s^(1/2) D_s^(3/2).
assert 2 * F(1, 4) == F(1, 2)
assert 2 * F(3, 4) == F(3, 2)
assert F(1, 2) + F(3, 2) == 2

# The period-integrated estimate needs D_s^(3/2) in L1_s;
# an L1_s bound on D_s alone is not enough (Jensen is in the wrong direction).
# Check a spike family: fixed integral D, unbounded integral D^(3/2).
for height in (F(10), F(100), F(1000)):
    width = 1 / height
    assert height * width == 1
    # Square the integral exactly: (H^(3/2) * H^(-1))^2 = H.
    assert height**3 * width**2 == height

# Scaling: omega_lambda(x)=lambda^(3/2) omega(lambda*x) fixes ||omega||_2;
# ||grad omega_lambda||_2^2 scales as lambda^2 and the quartic product
# integral |omega|^2 |S|^2 scales as lambda^3, matching B^(1/2)D^(3/2).
assert 3 == F(3, 2) * 2
assert 2 == 2  # enstrophy is invariant under this normalization

print("PASS: R3 L2-L6 interpolation exponents")
print("PASS: Hölder/CZ product exponents B_s^(1/2) D_s^(3/2)")
print("PASS: time L^(3/2) requirement cannot be replaced by time L^1")
print("PASS: scale consistency under enstrophy-preserving dilation")
print("SCOPE: exponent regression only; no analytic constants or profile certified")
