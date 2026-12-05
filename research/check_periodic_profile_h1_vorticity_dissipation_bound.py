#!/usr/bin/env python3
"""Algebraic/numerical checks for the periodic H1 vorticity estimate.

This checks the one-sided periodic derivative lemma and coefficient
bookkeeping. It does not prove the PDE integrations by parts.
"""
from fractions import Fraction as F
import math


def periodic_sup_bound(alpha, beta, period, mean_value):
    if alpha == 0:
        return mean_value + beta * period / 2
    return (
        (alpha * period * mean_value + beta * period)
        / (1 - math.exp(-alpha * period))
        - beta / alpha
    )


# The similarity drift contributes (1/2)*(1-d/2) D.
# In d=3 this is -D/4; the +Omega term contributes +D.
dimension = 3
drift_before_half = F(1) - F(dimension, 2)
drift_contribution = drift_before_half / 2
net_similarity_coefficient = F(1) + drift_contribution
assert drift_before_half == F(-1, 2)
assert drift_contribution == F(-1, 4)
assert net_similarity_coefficient == F(3, 4)


# Exact Young inequality:
# ab <= (nu/2) a^2 + b^2/(2 nu).
nu, a, b = F(3, 2), F(2, 3), F(5, 4)
young_gap = nu * a * a / 2 + b * b / (2 * nu) - a * b
assert young_gap == (nu * a - b) ** 2 / (2 * nu)
assert young_gap >= 0


# Test alpha/beta definitions from certified profile envelopes.
M1, M2, B_star, viscosity = 1.0, 3.0, 4.0, 2.0
alpha = max(2 * M1 - 1.5, 0.0)
beta = M2 * M2 * B_star / viscosity
assert math.isclose(alpha, 0.5)
assert math.isclose(beta, 18.0)
assert max(2 * 0.5 - 1.5, 0.0) == 0.0


# Smooth periodic test profile D(s)=2+cos(s), period 2*pi.
# Its mean is 2 and maximum is 3.
period = 2 * math.pi
mean_D = 2.0
max_D = 3.0
for alpha_test, beta_test in ((0.0, 1.0), (1.0, 0.1)):
    bound = periodic_sup_bound(alpha_test, beta_test, period, mean_D)
    for index in range(4096):
        s = period * index / 4096
        D = 2.0 + math.cos(s)
        D_prime = -math.sin(s)
        assert D_prime <= alpha_test * D + beta_test + 1e-12
    assert max_D <= bound + 1e-12

# Degenerate case: D is constant when alpha=beta=0.
assert math.isclose(periodic_sup_bound(0.0, 0.0, period, 2.0), 2.0)


# Pointwise consequence D^(3/2) <= sqrt(D_*) D for 0 <= D <= D_*.
D_star = 9.0
for D in (0.0, 0.25, 1.0, 4.0, 9.0):
    assert D ** 1.5 <= math.sqrt(D_star) * D + 1e-12

print("PASS: three-dimensional similarity-drift coefficient")
print("PASS: exact Young inequality bookkeeping")
print("PASS: alpha/beta profile-envelope definitions")
print("PASS: periodic one-sided derivative supremum lemma")
print("PASS: temporal L^(3/2) consequence")
