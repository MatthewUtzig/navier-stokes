#!/usr/bin/env python3
"""Exact-rational scaling check for the temporal Hölder obstruction.

The checker verifies the amplitude/width exponents in the smooth-bump
construction. It does not prove the Navier–Stokes PDE or profile identities.
Only the Python standard library is required.
"""
from fractions import Fraction as F


def spike_moments(n: int):
    if n <= 0:
        raise ValueError("n must be positive")
    amplitude = F(n)
    width = F(1, n * n)
    # Fixed bump integrals are normalized to int(phi^2)=1; int(phi^3)
    # is a positive n-independent constant; set it to 1 for scaling checks.
    e = amplitude**2 * width
    d = amplitude**2 * width
    mixed = amplitude**3 * width
    return e, d, mixed


def check_scaling():
    for n in range(2, 101):
        e, d, mixed = spike_moments(n)
        assert e == 1
        assert d == 1
        assert mixed == n
        assert mixed > F(1)
    return 99


def check_holder_exponents():
    # Two-factor Holder requires reciprocal exponents summing to one.
    # The claimed 4/3, 4/3 pair has reciprocal sum 3/2 instead.
    reciprocal_sum = F(3, 4) + F(3, 4)
    assert reciprocal_sum == F(3, 2)
    assert reciprocal_sum > 1
    return reciprocal_sum


def main():
    count = check_scaling()
    reciprocal_sum = check_holder_exponents()
    print(f"PASS: {count} exact-rational synchronized-spike scaling fixtures")
    print("PASS: fixed quadratic moments coexist with a mixed moment growing like n")
    print(f"PASS: claimed Holder reciprocal-exponent sum is {reciprocal_sum} > 1")
    print("LIMIT: the test fields are not Navier–Stokes profile solutions")


if __name__ == "__main__":
    main()
