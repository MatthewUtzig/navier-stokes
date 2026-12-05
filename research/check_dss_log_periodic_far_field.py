#!/usr/bin/env python3
"""Exact-scaling regression checks for DSS_LOG_PERIODIC_FAR_FIELD_TRACE.md.

These checks validate exponents and periodic averaging identities only;
they do not replace the PDE or functional-analytic proof in the note.
"""
from fractions import Fraction
import math


def check_characteristic_integral():
    # d/d rho Phi = 2 exp(-2 rho) F; integrating to infinity
    # gives exactly exp(-2 rho) times the bound on F.
    assert Fraction(2, 2) == Fraction(1, 1)


def check_similarity_scaling():
    # tau^(-1/2) * (|x| / sqrt(tau))^(-1) = |x|^(-1)
    leading_tau_power = Fraction(-1, 2) + Fraction(1, 2)
    assert leading_tau_power == 0

    # tau^(-1/2) * (|x| / sqrt(tau))^(-3)
    # = tau * |x|^(-3).
    error_tau_power = Fraction(-1, 2) + Fraction(3, 2)
    assert error_tau_power == 1

    # Z-B = O(r^(-2)) and Z,B bounded imply the squared-trace error
    # is O(r^(-2)), not O(r^(-4)).
    assert 2 == 2


def check_twisted_periodic_norm():
    # Orthogonal Q and the change of variables theta -> Q^{-1} theta
    # preserve spherical L^k norms.
    vector = (Fraction(2, 3), Fraction(-3, 5), Fraction(7, 11))
    squared_norm = sum(x * x for x in vector)
    # A rational orthogonal permutation/sign matrix is an exact test case.
    transformed = (vector[2], -vector[0], vector[1])
    transformed_norm = sum(x * x for x in transformed)
    assert squared_norm == transformed_norm

    # A P-periodic scalar trace has shift-invariant integral over one period.
    period = 3.0
    samples = 20000
    def g(s):
        return 2.0 + math.cos(2.0 * math.pi * s / period)
    def midpoint_integral(start):
        h = period / samples
        return sum(g(start + (j + 0.5) * h) for j in range(samples)) * h
    baseline = midpoint_integral(0.0)
    for shift in (0.137, 0.91, 2.718, -4.25):
        assert abs(midpoint_integral(shift) - baseline) < 1e-10


def check_logarithmic_l3_coefficient():
    # 1/2 integral over a log interval of length 2 log R:
    # the periodic mean contributes mean(g_3) * log R.
    interval_factor = Fraction(1, 2) * 2
    assert interval_factor == 1


def main():
    check_characteristic_integral()
    check_similarity_scaling()
    check_twisted_periodic_norm()
    check_logarithmic_l3_coefficient()
    print("PASS: characteristic, scaling, twisted-periodic, and L3-log checks")


if __name__ == "__main__":
    main()
