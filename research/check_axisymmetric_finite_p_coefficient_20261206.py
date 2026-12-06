#!/usr/bin/env python3
"""Exact-rational regression for the finite-p axisymmetric transport coefficient.

Checks the algebraic multiplier only; it is not a PDE proof.
"""
from fractions import Fraction as F

for p_int in (2, 3, 4, 5, 8, 16, 32, 101):
    p = F(p_int)
    # Integral of |xi|^(p-2) xi div(V xi), after integration by parts.
    transport_before_multiply = (p - 1) / p
    # div_5 V = 2a; multiply the full PDE identity by p.
    production_coefficient = p * transport_before_multiply * F(2)
    assert production_coefficient == 2 * (p - 1)
    # The induced Lp Gronwall exponent is the production coefficient / p.
    exponent = production_coefficient / p
    assert exponent == 2 * (p - 1) / p
    if p != 2:
        assert production_coefficient != 2  # catches the old missing (p-1)

print("PASS: exact finite-p production coefficient is 2(p-1)")
print("PASS: exact Lp Gronwall exponent is 2(p-1)/p")
print("PASS: p=2 special case agrees with the L2 identity")
print("LIMIT: algebraic coefficient check only; no PDE regularity conclusion")
