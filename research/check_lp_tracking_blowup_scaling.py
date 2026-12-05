#!/usr/bin/env python3
"""Exact rational checks for local Lp tracking-to-breakdown scaling."""
from fractions import Fraction

F = Fraction


def lower_gradient_exponent(p):
    # p=None represents infinity.
    return F(-1) if p is None else F(-1) + F(3, 2) / p


def smooth_extension_exponent(p):
    # A bounded gradient on a shrinking ball has this Lp volume factor.
    return F(0) if p is None else F(3, 2) / p


def main():
    exponents = [
        (F(1), F(1, 2)),
        (F(3, 2), F(0)),
        (F(2), F(-1, 4)),
        (F(3), F(-1, 2)),
        (F(4), F(-5, 8)),
        (F(6), F(-3, 4)),
        (None, F(-1)),
    ]
    for p, expected in exponents:
        lower = lower_gradient_exponent(p)
        smooth = smooth_extension_exponent(p)
        assert lower == expected, (p, lower, expected)
        assert lower - smooth == F(-1), (p, lower, smooth)
    assert lower_gradient_exponent(F(3, 2)) == 0
    assert lower_gradient_exponent(F(2)) == F(-1, 4)
    assert lower_gradient_exponent(None) == -1
    for p, _ in exponents:
        if p is not None and p > F(3, 2):
            assert lower_gradient_exponent(p) < 0
    print("PASS: exact gradient Lp scaling exponents for p=1, 3/2, 2, 3, 4, 6, infinity")
    print("PASS: tracking lower bound is exactly one tau power above smooth-extension scaling")
    print("PASS: p=2 yields the tau^(-1/4) enstrophy-gradient blow-up rate")
    print("SCOPE: scaling algebra only; profile and tracking hypotheses remain to be verified")


if __name__ == "__main__":
    main()
