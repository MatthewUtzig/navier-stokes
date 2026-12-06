#!/usr/bin/env python3
"""Exact exponent audit for the all-finite-p divergence-free pulse construction.

This checks the geometric-series exponents with fractions. It does not solve or
numerically approximate Navier-Stokes and does not verify a PDE profile.
"""
from fractions import Fraction


def gradient_exponent(n: int) -> int:
    # |I_n| r_n^{-2}, with |I_n|=2^{-n^2}, r_n=2^{-n}.
    return -n * n + 2 * n


def lp_exponent(n: int, p: Fraction) -> Fraction:
    # |I_n| r_n^{3-3p/2}.
    return Fraction(-n * n) + n * (Fraction(3, 2) * p - 3)


def assert_eventually_decreasing_quadratic(p: Fraction) -> None:
    # For any fixed finite p, exponent = -n^2 + A n; its first difference
    # is -2n-1+A, strictly negative once n>(A-1)/2.
    A = Fraction(3, 2) * p - 3
    threshold = (A - 1) / 2
    n0 = max(1, threshold.numerator // threshold.denominator + 1)
    for n in range(n0, n0 + 100):
        assert lp_exponent(n + 1, p) < lp_exponent(n, p)
    assert gradient_exponent(n0 + 1) < gradient_exponent(n0)


def main() -> None:
    assert gradient_exponent(1) == 1
    assert gradient_exponent(2) == 0
    assert gradient_exponent(3) == -3
    assert gradient_exponent(4) == -8

    ps = [Fraction(2), Fraction(3), Fraction(4), Fraction(6),
          Fraction(10), Fraction(100), Fraction(7, 2)]
    for p in ps:
        assert_eventually_decreasing_quadratic(p)
        # Once n exceeds A=3p/2-3, the exponent -n^2+A*n is negative.
        A = Fraction(3, 2) * p - 3
        first_negative_n = max(1, A.numerator // A.denominator + 1)
        for n in (first_negative_n, first_negative_n + 1, first_negative_n + 100):
            assert lp_exponent(n, p) < 0

    # Peak Lp tail exponent is n*(3p/2-3): zero at p=2, positive for p>2.
    for p in ps:
        peak_slope = Fraction(3, 2) * p - 3
        assert peak_slope == 0 if p == 2 else peak_slope > 0

    print("PASS: exact rational exponent checks for gradient and all tested p.")
    print("Scope: algebraic summability/tail scaling only; no PDE verification.")


if __name__ == "__main__":
    main()
