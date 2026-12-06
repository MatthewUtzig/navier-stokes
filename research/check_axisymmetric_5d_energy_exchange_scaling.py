#!/usr/bin/env python3
"""Exact rational scaling checks; no PDE or blow-up verification."""
from fractions import Fraction as Q

dimension = Q(5)
amplitude_xi = Q(-3, 2)
derivative_order = Q(1)
radius_weight = Q(-2)

exponents = {
    "xi_L2_squared": 2 * amplitude_xi + dimension,
    "grad_xi_L2_squared": 2 * (amplitude_xi - derivative_order) + dimension,
    "Gamma_sup": amplitude_xi + 2,
    "weighted_source_integral": 4 * amplitude_xi + radius_weight + dimension,
    "xi_squared_L52": 2 * amplitude_xi + dimension / Q(5, 2),
    "weighted_source_integrated_over_heat_time": (
        4 * amplitude_xi + radius_weight + dimension + 2
    ),
}
expected = {
    "xi_L2_squared": Q(2),
    "grad_xi_L2_squared": Q(0),
    "Gamma_sup": Q(1, 2),
    "weighted_source_integral": Q(-3),
    "xi_squared_L52": Q(-1),
    "weighted_source_integrated_over_heat_time": Q(-1),
}
for key, value in expected.items():
    assert exponents[key] == value, (key, exponents[key], value)
print("PASS: exact rational scaling exponents")
for key in expected:
    print(f"{key}: {exponents[key]}")
print("Scope: functional dilation check only; no NS trajectory or blow-up claim.")
