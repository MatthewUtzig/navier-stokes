#!/usr/bin/env python3
"""Exact-rational checks for the q=2 DSS compressive-strain budget."""
from fractions import Fraction as F

# Sharp 3D Sobolev constant:
# C_S^6 = 16 / (27*pi^4); keep the pi^-4 factor symbolic.
cs6_rational = F(16, 27)

# q=2 gives theta=3/4, so (1-theta)*(4*theta)^(theta/(1-theta))
# = (1/4)*3^3 = 27/4.
theta = F(3, 4)
young_prefactor = (1 - theta) * (4 * theta) ** 3
assert young_prefactor == F(27, 4)

# Exact product Young coefficient: (27/4)*(16/27) = 4, times pi^-4.
c2_rational = young_prefactor * cs6_rational
assert c2_rational == F(4, 1)

# Integral_0^infty r^2/(1+r)^4 dr = Beta(3,1) = 1/3.
radial_integral = F(1, 3)

# ||sigma_-||_2^2 <= (2/3)*(4*pi*C1^2)*(1/3)
# = (8*pi/9)*C1^2; its square has rational factor 64/81.
sigma_l2_sq_rational = F(2, 3) * 4 * radial_integral
assert sigma_l2_sq_rational == F(8, 9)
sigma_l2_fourth_rational = sigma_l2_sq_rational**2
assert sigma_l2_fourth_rational == F(64, 81)

# Doubled q=2 Gronwall coefficient:
# 2*(4/pi^4)*(64*pi^2/81) = 512/(81*pi^2).
doubled_growth_rational = 2 * c2_rational * sigma_l2_fourth_rational
assert doubled_growth_rational == F(512, 81)

print("PASS: exact q=2 profile-decay strain-budget factors")
print("C2_sharp = 4/pi^4")
print("||sigma_-||_2^2 <= (8*pi/9) C1^2")
print("||sigma_-||_2^4 <= (64*pi^2/81) C1^4")
print("doubled_growth <= (512/(81*pi^2)) C1^4 nu^-3")
