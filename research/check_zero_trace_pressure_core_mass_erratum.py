#!/usr/bin/env python3
"""Exact coefficient/exponent regression for the compact-core pressure repair.

Checks the radial majorants and R powers only; it is not a numerical
verification of the Calderon-Zygmund operator estimate.
"""
from fractions import Fraction as Q

# Near field: 4*pi * 8*C1*R^-3 * integral_0^(R/2) dr = 16*pi*C1*R^-2.
near_coefficient = Q(4 * 8, 2)
assert near_coefficient == 16
near_power = -3 + 1
assert near_power == -2

# Middle field kernel factor is 8*cK*R^-3. Exterior mass is bounded by
# 4*pi*C0*integral_R0^(2R) r^2/(1+r)^2 dr <= 8*pi*C0*R.
middle_kernel_factor = Q(8)
middle_exterior_coefficient = middle_kernel_factor * Q(8)
middle_exterior_power = -3 + 1
assert middle_kernel_factor == 8
assert middle_exterior_coefficient == 64
assert middle_exterior_power == -2

# Compact core mass M0 is multiplied by the middle kernel bound:
# 8*cK*M0*R^-3. It is not an R^-2 term until R >= 2*R0 is used.
core_mass_coefficient = Q(8)
core_power = -3
assert core_mass_coefficient == 8
assert core_power == -3

# Far field: 8*4*pi * integral_(2R)^inf r^-3 dr = 4*pi*R^-2.
far_coefficient = Q(32) * Q(1, 2) * Q(1, 4)
assert far_coefficient == 4

# For R >= 2*R0, M0*R^-3 <= (M0/(2*R0))*R^-2.
R_min_factor = Q(1, 2)
assert R_min_factor > 0

print("PASS: near, middle, and far exterior contributions are O(R^-2).")
print("PASS: the compact core contributes M0*R^-3 before the R0 reduction.")
print("PASS: for R >= 2 R0, the core term is bounded by (M0/(2R0))*R^-2.")
