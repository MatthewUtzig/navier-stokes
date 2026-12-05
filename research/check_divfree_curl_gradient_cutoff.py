#!/usr/bin/env python3
"""Exact exponent checks for the O(R^-1/2) homogeneous-H1 cutoff error."""
from fractions import Fraction


def cutoff_error_coefficients(C0, C1, Cchi, R):
    raw = (C0, C1, Cchi, R)
    if any(isinstance(v, (bool, float)) for v in raw):
        raise ValueError("booleans/floats are not exact proof inputs")
    values = [Fraction(v) for v in raw]
    C0, C1, Cchi, R = values
    if min(C0, C1, Cchi, R) < 0 or R < 1:
        raise ValueError("nonnegative constants and R >= 1 required")
    tail_grad_sq_without_4pi = C1**2 / R
    annular_cutoff_sq_without_4pi = C0**2 * Cchi**2 / R
    return tail_grad_sq_without_4pi, annular_cutoff_sq_without_4pi


def main():
    a = cutoff_error_coefficients("2", "3", "4", "10")
    b = cutoff_error_coefficients("2", "3", "4", "20")
    assert a == (Fraction(9, 10), Fraction(32, 5))
    assert b == (Fraction(9, 20), Fraction(16, 5))
    assert b[0] == a[0] / 2 and b[1] == a[1] / 2
    print("PASS: gradient-tail and annular cutoff errors scale as 1/R")
    print("PASS: doubling R halves both squared-error bounds")
    for bad in (("1", "1", "1", "0"), ("1", "1", "1", "-1"), (1.0, "1", "1", "1")):
        try:
            cutoff_error_coefficients(*bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid cutoff radius accepted: {bad!r}")
    print("PASS: invalid cutoff radii rejected")


if __name__ == "__main__":
    main()
