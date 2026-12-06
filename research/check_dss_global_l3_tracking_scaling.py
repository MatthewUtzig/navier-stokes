#!/usr/bin/env python3
"""Exact exponent audit for the similarity-variable L3 tracking obstruction."""
from fractions import Fraction as F

# E_(eps,R)(y) = eps R^(-1/2) V(y/R)
# grad L2 and L6 scale as eps; L2 as eps*R; L3 as eps*R^(1/2).
alpha = F(1, 16)
beta = F(1, 4)
exponents = {
    "grad_L2_y": alpha,
    "L6_y": alpha,
    "L2_y": alpha - beta,
    "physical_L2_x": alpha - beta + F(1, 4),
    "L3_y_and_physical_L3_x": alpha - beta / 2,
}
expected = {
    "grad_L2_y": F(1, 16),
    "L6_y": F(1, 16),
    "L2_y": F(-3, 16),
    "physical_L2_x": F(1, 16),
    "L3_y_and_physical_L3_x": F(-1, 16),
}
assert exponents == expected, (exponents, expected)
assert exponents["grad_L2_y"] > 0
assert exponents["L6_y"] > 0
assert exponents["physical_L2_x"] > 0
assert exponents["L3_y_and_physical_L3_x"] < 0
physical_support_radius_exponent = F(1, 2) - beta
assert physical_support_radius_exponent == F(1, 4) > 0
for name, exponent in exponents.items():
    print(f"{name}: tau^{exponent}")
print(f"physical_support_radius: tau^{physical_support_radius_exponent}")
print("PASS: exact-rational scaling obstruction")
