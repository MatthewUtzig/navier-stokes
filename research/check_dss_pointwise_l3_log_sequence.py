#!/usr/bin/env python3
"""Exact-rational checks for pointwise logarithmic L3 sequence extraction."""
from fractions import Fraction


def sequence_l3_lower(K, alpha, P, n):
    if any(isinstance(v, (bool, float)) for v in (K, alpha, P)):
        raise ValueError("floats/booleans are not exact proof inputs")
    K, alpha, P = Fraction(K), Fraction(alpha), Fraction(P)
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer")
    if min(K, alpha, P) <= 0:
        raise ValueError("K, alpha and P must be positive")
    cube_lower = K * alpha * n / 32
    log_cube_coefficient = K * alpha / (64 * P)
    # For any s in [nP,(n+1)P], s <= 2nP for n >= 1.
    assert cube_lower >= log_cube_coefficient * ((n + 1) * P)
    return cube_lower, log_cube_coefficient


def main():
    for n in range(1, 101):
        cube, log_coeff = sequence_l3_lower("2", "1/2", "3/4", n)
        assert cube == Fraction(n, 32)
        assert log_coeff == Fraction(1, 48)
        assert cube >= log_coeff * ((n + 1) * Fraction(3, 4))
    print("PASS: pointwise sequence L3-cube lower bound")
    print("PASS: logarithmic-time coefficient")
    print("PASS: all integer phase intervals n=1..100")
    for bad in (0, -1, True, 1.5):
        try:
            sequence_l3_lower("1", "1", "1", bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid index accepted: {bad!r}")
    print("PASS: invalid indices rejected")


if __name__ == "__main__":
    main()
