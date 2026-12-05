#!/usr/bin/env python3
"""Exact exponent bookkeeping for the n=3, s=1/2 Sobolev normalization."""
from fractions import Fraction as Q

def test_extremizer_integral_ratio_exponents():
    # (pi^2/4)^(2/3) / (pi^2/2) = 2^(-1/3) pi^(-2/3).
    pi_exponent = Q(4, 3) - Q(2)
    two_exponent = -Q(4, 3) + Q(1)
    assert pi_exponent == -Q(2, 3)
    assert two_exponent == -Q(1, 3)

def test_twelfth_power_constant():
    # (2^(-1/6) pi^(-1/3))^12 = 2^(-2) pi^(-4).
    assert -Q(12, 6) == -2
    assert -Q(12, 3) == -4
    assert Q(1, 2**2) == Q(1, 4)

if __name__ == "__main__":
    tests = [test_extremizer_integral_ratio_exponents, test_twelfth_power_constant]
    for t in tests:
        t()
    print(f"{len(tests)}/{len(tests)} exact exponent checks passed")
