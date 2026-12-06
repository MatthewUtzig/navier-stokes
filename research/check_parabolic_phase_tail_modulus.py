#!/usr/bin/env python3
"""Exact-rational regression for the parabolic phase-tail modulus constants."""
from fractions import Fraction


def delta(eps: Fraction, P: Fraction, M0: Fraction,
          M1: Fraction, Mminus1: Fraction) -> Fraction:
    assert eps > 0 and P > 0
    assert M0 > 0 and M1 > 0 and Mminus1 > 0
    return min(P / 2, eps**2 / (32 * M0**2 * M1 * Mminus1))


def check():
    cases = [
        (Fraction(1, 2), Fraction(4), Fraction(2), Fraction(2), Fraction(1)),
        (Fraction(1, 4), Fraction(2), Fraction(1), Fraction(3), Fraction(2)),
        (Fraction(3, 4), Fraction(1), Fraction(1), Fraction(1), Fraction(1)),
    ]
    for eps, period, m0, m1, dm in cases:
        d = delta(eps, period, m0, m1, dm)
        assert 0 < d <= period / 2
        modulus_sq = 8 * m0**2 * m1 * dm * d
        assert modulus_sq <= eps**2 / 4
        lower_bound = eps * d / 2
        assert lower_bound > 0
        print(f"PASS eps={eps}, delta={d}, integrated-tail lower bound={lower_bound}")


if __name__ == "__main__":
    check()
