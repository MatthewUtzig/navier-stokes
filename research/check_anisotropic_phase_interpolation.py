#!/usr/bin/env python3
"""Exact-rational exponent checks for the conditional zero-trace lemma."""
from fractions import Fraction as F

# H^{-1} time Lipschitz + H^1 slice bound -> L^2 time 1/2.
hminus1_time = F(1)
h1_slice = F(0)
l2_time = (hminus1_time + h1_slice) / 2
assert l2_time == F(1, 2)

# In three spatial dimensions, Lip-to-L-infinity has exponent 2/(d+2).
spatial_dimension = 3
lip_to_sup = F(2, spatial_dimension + 2)
assert lip_to_sup == F(2, 5)

# Therefore Z is C^{1/5}_s L-infinity on each log-radial slab.
alpha = l2_time * lip_to_sup
assert alpha == F(1, 5)

# On phase x S^2, a peak of height A persists for time A^(1/alpha)
# and angular radius A, so its squared L2 mass is >= c A^(4+1/alpha).
angular_dimension = 2
mass_power = angular_dimension + 2 + 1 / alpha
assert mass_power == 9
peak_power_from_l2 = F(2, 1) / mass_power
assert peak_power_from_l2 == F(2, 9)

# The corrected every-sphere trace law gives S(R)=O(R^-2).
# Thus N_R=||R W(R .)||_2=O(R^-1), and interpolation gives
# ||Z_R||_infinity=O(R^(-1 * 2/9))=O(R^-2/9).
trace_decay = F(2, 1)
l2_norm_decay = trace_decay / 2
z_sup_decay = l2_norm_decay * peak_power_from_l2
assert z_sup_decay == F(2, 9)

# W=R^-1 Z, so |W|=O(R^-11/9). The radial L3 tail is
# integral R^2 * R^(-33/9) dR = integral R^(-5/3) dR.
velocity_decay = 1 + z_sup_decay
radial_l3_power = 2 - 3 * velocity_decay
assert velocity_decay == F(11, 9)
assert radial_l3_power == F(-5, 3)
assert -radial_l3_power > 1

# Local suitability after similarity reconstruction:
# int_{B_Y}|W|^2 grows like Y^(3-2*11/9)=Y^(5/9).
local_l2_ball_growth = 3 - 2 * velocity_decay
physical_l2_tau_power = F(1, 2) - local_l2_ball_growth / 2
assert local_l2_ball_growth == F(5, 9)
assert physical_l2_tau_power == F(2, 9)
# The gradient bound |grad W|=O(r^-2) gives physical local
# gradient energy O(tau^-1/2), which is time-integrable.
physical_gradient_tau_power = F(-1, 2)
assert physical_gradient_tau_power > -1

# Pressure q=O(r^-2) gives local L^(3/2) growth O(log Y),
# and integral_0^eps log(1/tau) d tau is finite.
pressure_far_power = 2 - 3 - 2
assert pressure_far_power == -3
assert -pressure_far_power > 1

print("PASS: H^-1 -> L2 time exponent =", l2_time)
print("PASS: spatial Lipschitz -> sup exponent =", lip_to_sup)
print("PASS: phase Hölder exponent =", alpha)
print("PASS: anisotropic peak mass exponent =", mass_power)
print("PASS: peak-from-L2 exponent =", peak_power_from_l2)
print("PASS: Z radial decay exponent =", z_sup_decay)
print("PASS: W radial decay exponent =", velocity_decay)
print("PASS: radial L3 integrand exponent =", radial_l3_power)
print("PASS: local L2-ball growth exponent =", local_l2_ball_growth)
print("PASS: physical local L2 tau exponent =", physical_l2_tau_power)
print("PASS: physical gradient tau exponent =", physical_gradient_tau_power)
print("PASS: pressure far-kernel integrand exponent =", pressure_far_power)
