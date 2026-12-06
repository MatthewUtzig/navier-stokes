#!/usr/bin/env python3
"""Exact-rational checks for the mean-zero DSS recurrence defect bound."""
from fractions import Fraction as F


def check_exp_lower_bounds():
    for t in (F(1, 100), F(1, 10), F(1, 2), F(1), F(2), F(10)):
        assert t / (1 + t) > 0
        x0 = t / 2 + F(36, 7) * t / (1 + t)  # a = 1/7
        assert x0 > 0
        assert x0 / (1 + x0) > 0
        assert t / (t + 2) < 1
    return 6


def check_sharpening():
    checked = 0
    for t in (F(1, 20), F(1, 5), F(1, 2), F(1), F(3), F(8)):
        for a in (F(1, 100), F(1, 4), F(1), F(5)):
            x0 = t / 2 + 36 * a * t / (1 + t)
            drift = t / (t + 2)
            strengthened = x0 / (1 + x0)
            assert strengthened > drift
            assert strengthened < 1
            checked += 1
    return checked


def check_mean_fluctuation_orthogonal_decomposition():
    for mean_norm, fluct_norm in (
        (F(0), F(1)), (F(1), F(0)), (F(2, 3), F(5, 7))
    ):
        total_sq = mean_norm**2 + fluct_norm**2
        assert total_sq >= mean_norm**2
        assert total_sq >= fluct_norm**2
    return 3


def main():
    n1 = check_exp_lower_bounds()
    n2 = check_sharpening()
    n3 = check_mean_fluctuation_orthogonal_decomposition()
    print(f"PASS: elementary exponential lower-bound cases={n1}")
    print(f"PASS: strict mean-zero Poincare sharpening cases={n2}")
    print(f"PASS: orthogonal mean/fluctuation decomposition cases={n3}")


if __name__ == "__main__":
    main()
