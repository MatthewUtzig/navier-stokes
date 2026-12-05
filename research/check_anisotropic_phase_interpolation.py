#!/usr/bin/env python3
"""Exact-rational exponent checks for the conditional zero-trace lemma."""
from fractions import Fraction as F

# H^-1 time Lipschitz + H^1 slice bound -> L2 time 1/2.
hminus1_time = F(1)
h1_slice = F(0)
l2_time = (hminus1_time + h1_slice) / 2
assert l2_time == F(1, 2)

# In three spatial dimensions, Lip-to-L-infinity has exponent 2/(d+2).
spatial_dimension = 3
lip_to_sup = F(2, spatial_dimension + 2)
assert lip_to_sup == F(2, 5)
alpha = l2_time * lip_to_sup
assert alpha == F(1, 5)

def interpolation_exponent(alpha_value: F, sphere_dim: int = 2):
    if alpha_value <= 0 or sphere_dim < 1:
        raise ValueError("alpha and sphere dimension must be positive")
    mass_power = F(2) + F(1, 1) / alpha_value + sphere_dim
    return mass_power, F(2, 1) / mass_power

def tail_decay_from_zero_trace(alpha_value: F, sphere_dim: int = 2):
    mass_power, _ = interpolation_exponent(alpha_value, sphere_dim)
    beta = F(1, 1) / mass_power
    return beta, F(1, 1) + beta

def l3_tail_integrable(alpha_value: F, dimension: int = 3):
    if dimension < 2:
        raise ValueError("dimension must be at least two")
    beta, velocity_decay_value = tail_decay_from_zero_trace(alpha_value, dimension - 1)
    # Integral r^(d-1-3(1+beta)) dr converges iff 3 beta > d-3.
    margin = F(3) * beta - (dimension - 3)
    return beta, velocity_decay_value, margin, margin > 0

# Phase x S^2 peak interpolation.
angular_dimension = 2
mass_power, peak_power_from_l2 = interpolation_exponent(alpha, angular_dimension)
assert mass_power == 9
assert peak_power_from_l2 == F(2, 9)

# S(R)=O(R^-1) means N_R=||R W(R .)||_2=O(R^-1/2).
trace_decay = F(1, 1)
l2_norm_decay = trace_decay / 2
z_sup_decay = l2_norm_decay * peak_power_from_l2
assert z_sup_decay == F(1, 9)
velocity_decay = 1 + z_sup_decay
radial_l3_power = 2 - 3 * velocity_decay
assert velocity_decay == F(10, 9)
assert radial_l3_power == F(-4, 3)
assert -radial_l3_power > 1

# Pressure CZ far tail: r^2 * r^-3 * r^-2 = r^-3, integrable.
pressure_far_power = 2 - 3 - 2
assert pressure_far_power == -3
assert -pressure_far_power > 1

# General-dimension criterion and exact endpoint checks.
beta3, decay3, margin3, integrable3 = l3_tail_integrable(alpha, 3)
assert beta3 == F(1, 9) and decay3 == F(10, 9)
assert margin3 == F(1, 3) and integrable3
for a in (F(1, 10), F(1, 5), F(1, 2), F(1)):
    assert l3_tail_integrable(a, 3)[3]
assert not l3_tail_integrable(alpha, 4)[3]

print("PASS: H^-1 -> L2 time exponent =", l2_time)
print("PASS: spatial Lipschitz -> sup exponent =", lip_to_sup)
print("PASS: phase Hölder exponent =", alpha)
print("PASS: anisotropic peak mass exponent =", mass_power)
print("PASS: peak-from-L2 exponent =", peak_power_from_l2)
print("PASS: Z radial decay exponent =", z_sup_decay)
print("PASS: W radial decay exponent =", velocity_decay)
print("PASS: radial L3 integrand exponent =", radial_l3_power)
print("PASS: pressure far-kernel integrand exponent =", pressure_far_power)
print("PASS: general-dimensional L3 criterion; 3D margin =", margin3)
print("PASS: 4D is not covered by the same alpha=1/5 bounds")
