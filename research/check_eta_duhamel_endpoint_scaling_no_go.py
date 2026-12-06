#!/usr/bin/env python3
"""Exact exponent audit for the eta Duhamel parabolic concentration test."""
from fractions import Fraction

DIM = 5
P_IN = Fraction(5, 3)
P_OUT = Fraction(5, 1)
AMP_F = Fraction(-3, 1)   # f_eps(x) = eps^-3 f(x/eps)
AMP_SOURCE = Fraction(-2, 1)
DERIVATIVE = Fraction(-1, 1)
TIME_WIDTH = Fraction(2, 1)  # eps^2
HEAT_DERIVATIVE_AMPLITUDE = AMP_F + DERIVATIVE
OUTPUT_AMPLITUDE = AMP_SOURCE + TIME_WIDTH + HEAT_DERIVATIVE_AMPLITUDE
INPUT_SPATIAL_EXPONENT = AMP_F + DIM / P_IN
OUTPUT_SPATIAL_EXPONENT = OUTPUT_AMPLITUDE + DIM / P_OUT
OUTPUT_TIME_EXPONENT = OUTPUT_SPATIAL_EXPONENT + TIME_WIDTH

assert INPUT_SPATIAL_EXPONENT == 0
assert OUTPUT_AMPLITUDE == -4
assert OUTPUT_SPATIAL_EXPONENT == -3
assert OUTPUT_TIME_EXPONENT == -1

# Heat-kernel time-integrability exponents for the energy-class product.
P = Fraction(5, 3)
Q_ENDPOINT = Fraction(5, 2)
Q_TARGET = Fraction(5, 1)
def gamma(p, q, dimension=DIM, derivative_order=1):
    """Heat-kernel time singularity for D^m e^(nu t Delta): t^-gamma."""
    return Fraction(derivative_order, 2) + Fraction(dimension, 2) * (1 / p - 1 / q)


def time_integrable(p, q, dimension=DIM, derivative_order=1):
    return gamma(p, q, dimension, derivative_order) < 1

assert gamma(P, Q_ENDPOINT) == 1       # logarithmic endpoint
assert gamma(P, Q_TARGET) == Fraction(3, 2)  # nonintegrable power
assert gamma(P, Fraction(12, 5)) == Fraction(23, 24)  # q=2.4 is subcritical
assert time_integrable(P, Fraction(12, 5))
assert not time_integrable(P, Q_ENDPOINT)
assert not time_integrable(P, Q_TARGET)
# General threshold: 1/p - 1/q < (2-m)/d for an m-th derivative.
for q in (Fraction(2), Fraction(12, 5), Fraction(5, 2), Fraction(5), Fraction(10)):
    assert time_integrable(P, q) == (Fraction(1, 1) / P - Fraction(1, 1) / q < Fraction(1, 5))

print({
    "input_L1_L53_lorentz_scale_exponent": str(INPUT_SPATIAL_EXPONENT),
    "output_L1_L5_lorentz_scale_exponent": str(OUTPUT_TIME_EXPONENT),
    "gamma_p5_3_to_q5_2": str(gamma(P, Q_ENDPOINT)),
    "gamma_p5_3_to_q5": str(gamma(P, Q_TARGET)),
    "elementary_time_integrability": "q < 5/2",
    "conclusion": "operator_unbounded_by_epsilon^(-1)_concentration",
})
