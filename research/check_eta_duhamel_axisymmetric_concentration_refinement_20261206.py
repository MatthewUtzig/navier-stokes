#!/usr/bin/env python3
"""Exact rational scaling audit for the O(4)-radial eta Duhamel obstruction."""
from fractions import Fraction

DIM = 5
P_IN = Fraction(5, 3)
P_OUT = Fraction(5, 1)
F_AMPLITUDE = Fraction(-3, 1)
SOURCE_AMPLITUDE = Fraction(-2, 1)
TIME_EXPONENT = Fraction(2, 1)
DERIVATIVE_EXPONENT = Fraction(-1, 1)

input_spatial = F_AMPLITUDE + Fraction(DIM, 1) / P_IN
input_time = SOURCE_AMPLITUDE + input_spatial + TIME_EXPONENT
output_amplitude = SOURCE_AMPLITUDE + TIME_EXPONENT + F_AMPLITUDE + DERIVATIVE_EXPONENT
output_spatial = output_amplitude + Fraction(DIM, 1) / P_OUT
output_time = output_spatial + TIME_EXPONENT

assert input_spatial == 0
assert input_time == 0  # L1_t L^(5/3,1)_x source norm is scale invariant
assert output_amplitude == -4
assert output_spatial == -3
assert output_time == -1

def gamma(p, q):
    return Fraction(1, 2) + Fraction(DIM, 2) * (1 / p - 1 / q)

assert gamma(P_IN, Fraction(5, 2)) == 1
assert gamma(P_IN, P_OUT) == Fraction(3, 2)
assert gamma(P_IN, Fraction(12, 5)) == Fraction(23, 24)

print({
    "transverse_symmetry": "O(4)-radial preserved by heat semigroup",
    "input_spatial_scale": str(input_spatial),
    "input_time_integrated_scale": "0",
    "output_amplitude_scale": str(output_amplitude),
    "output_L5_spatial_scale": str(output_spatial),
    "output_L1_time_scale": str(output_time),
    "endpoint_heat_exponent": str(gamma(P_IN, P_OUT)),
    "conclusion": "O(4)-radial counterexample has epsilon^(-1) output growth",
})
