#!/usr/bin/env python3
"""Exact-rational checks for the DSS physical-time logarithmic L3 rate."""
from fractions import Fraction


def time_change_ratio(n: int, s: Fraction, P: Fraction) -> Fraction:
    if type(n) is not int or n < 1 or s < 0 or P <= 0:
        raise ValueError("require n>=1, s>=0 and P>0")
    return Fraction(n, 1) / (s + n * P)


def physical_rate_coefficient(theta: Fraction, K: Fraction, a: Fraction, P: Fraction) -> Fraction:
    if not (0 < theta < 1) or K <= 0 or a <= 0 or P <= 0:
        raise ValueError("require 0<theta<1 and K,a,P>0")
    return theta * K * a / P


def test_time_change_factor_converges_from_below():
    P, s = Fraction(3, 2), Fraction(7, 5)
    target = 1 / P
    ratios = [time_change_ratio(n, s, P) for n in (1, 2, 10, 100, 10_000)]
    assert all(r < target for r in ratios)
    assert ratios == sorted(ratios)
    assert target - ratios[-1] < Fraction(1, 10_000)


def test_rate_coefficient_scales_linearly_with_theta():
    K, a, P = Fraction(5, 3), Fraction(2, 7), Fraction(4, 5)
    low = physical_rate_coefficient(Fraction(1, 4), K, a, P)
    high = physical_rate_coefficient(Fraction(3, 4), K, a, P)
    assert high == 3 * low


def test_invalid_parameters_rejected():
    for args in (
        (Fraction(0), Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(1), Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(1, 2), Fraction(0), Fraction(1), Fraction(1)),
        (Fraction(1, 2), Fraction(1), Fraction(-1), Fraction(1)),
        (Fraction(1, 2), Fraction(1), Fraction(1), Fraction(0)),
    ):
        try:
            physical_rate_coefficient(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid physical-rate parameters accepted")


if __name__ == "__main__":
    tests = [
        test_time_change_factor_converges_from_below,
        test_rate_coefficient_scales_linearly_with_theta,
        test_invalid_parameters_rejected,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
