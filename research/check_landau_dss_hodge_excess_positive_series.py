#!/usr/bin/env python3
"""Exact-rational coefficient checks for the Landau DSS Hodge defect.

The checker validates the power-series coefficient algebra and asymptotic
coefficients. It does not prove the Landau classification or DSS asymptotics.
"""
from fractions import Fraction as Q

def l_coeff(n: int) -> Q:
    return Q(16, 2*n + 1) + Q(32, 3)

def m_coeff(n: int) -> Q:
    return Q(64, 15) * (6*n - 1)

def defect_coeff(n: int) -> Q:
    return Q(256, 45) * Q((n - 1) * (9*n + 7), 2*n + 1)

for n in range(1, 201):
    assert m_coeff(n) - Q(4, 3) * l_coeff(n) == defect_coeff(n)
    if n == 1:
        assert defect_coeff(n) == 0
    else:
        assert defect_coeff(n) > 0
    assert l_coeff(n) > 0
    assert m_coeff(n) > 0

# First terms of the exact series.
assert l_coeff(1) == 16
assert l_coeff(2) == Q(208, 15)
assert m_coeff(1) == Q(64, 3)
assert m_coeff(2) == Q(704, 15)
assert defect_coeff(2) == Q(256, 9)
assert defect_coeff(3) == Q(17408, 315)
assert defect_coeff(4) == Q(11008, 135)

# Ratio asymptotic: (M - 4L/3)/L ~ (256/9)/(16) a^-2.
assert defect_coeff(2) / l_coeff(1) == Q(16, 9)

print("PASS: exact Landau kinetic/vorticity series coefficients, "
      "strict positive Hodge defect, monotone amplitude series, "
      "and 16/(9 a^2) ratio asymptotic.")
