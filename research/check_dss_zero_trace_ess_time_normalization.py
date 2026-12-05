#!/usr/bin/env python3
"""Exact chain-rule coefficient audit for DSS physical-time reconstruction."""
from fractions import Fraction as F


def residual_coefficient(a: F) -> F:
    # Profile operator has coefficient 1 on d_s W.
    # The physical ansatz s=a*log(T/tau) contributes coefficient a.
    return a - F(1)


def physical_period_exponent(a: F) -> F:
    # A profile period S corresponds to tau -> exp(-S/a)*tau.
    return F(1) / a


assert residual_coefficient(F(1)) == 0
assert residual_coefficient(F(1, 2)) == F(-1, 2)
assert physical_period_exponent(F(1)) == 1
assert physical_period_exponent(F(1, 2)) == 2

# The spatial scaling is independent of the speed a.
velocity_power = F(-1, 2)
length_power = F(1, 2)
critical_l3_power = 3 * velocity_power + 3 * length_power
gradient_pointwise_power = velocity_power - length_power
gradient_l2_power = gradient_pointwise_power + F(3, 2) * length_power
assert critical_l3_power == 0
assert gradient_pointwise_power == -1
assert gradient_l2_power == F(-1, 4)

print("PASS: a=1 is required for the stated profile equation")
print("PASS: a=1/2 leaves residual coefficient -1/2 on d_s W")
print("PASS: DSS physical scale is exp(-S/a)")
print("PASS: gradient L2 and velocity L3 scaling are unchanged")
print("LIMIT: chain-rule audit only; no PDE profile or certificate is verified")
