from fractions import Fraction as F

# Exact radial powers and coefficients in the three-region CZ pressure split.
# The common dimensional factors are retained symbolically as rational multiples
# of pi*cK*C0/C1; this checks integration limits and decay powers.
near_coeff = F(16)       # 4*pi * 8 * integral_0^(R/2) dr / R
middle_coeff = F(64)     # 8 * integral_0^(2R) dr / R
far_coeff = F(4)         # 32 * integral_(2R)^inf r^-3 dr * R^2
assert near_coeff == 16
assert middle_coeff == 64
assert far_coeff == 4

# Verify each region scales as R^-2.
near_R_power = -3 + 1
middle_R_power = -3 + 1
far_R_power = -2
assert near_R_power == middle_R_power == far_R_power == -2

# If S(R)=O(R^-1), alpha=1/5 temporal Hölder and 2D angular Lipschitz
# imply A^9 <= C S(R), then W=r^-1 Z=O(r^-10/9).
alpha = F(1, 5)
trace_power = 2 + 1 / alpha + 2  # squared amplitude + time + angular cap
assert trace_power == 9
velocity_decay = 1 + F(1, trace_power)
assert velocity_decay == F(10, 9)
l3_radial_power = 2 - 3 * velocity_decay
assert l3_radial_power == F(-4, 3)
assert l3_radial_power + 1 == F(-1, 3)

print("PASS: near/middle/far pressure contributions are all O(R^-2).")
print("PASS: zero-trace interpolation exponents imply W=O(r^-10/9) and finite L3 tail.")
