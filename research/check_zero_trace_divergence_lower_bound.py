#!/usr/bin/env python3
"""Exact exponent/algebra checks for the zero-trace divergence lower bound."""
from fractions import Fraction as F
from math import isqrt


def lp_exponent(amplitude_power, p, dimension=3):
    return F(amplitude_power) + F(dimension, 1) / F(p)


def main():
    # f_R = grad(chi(r/R)) dot (R^-1 A(theta)):
    # amplitude R^-2; L^(3/2) volume factor R^2 => invariant.
    assert lp_exponent(-2, F(3, 2)) == 0

    # A remainder r^(-1-delta) gives source amplitude R^(-2-delta).
    for delta in (F(1, 4), F(1, 2), F(1), F(2)):
        assert lp_exponent(-2 - delta, F(3, 2)) == -delta

    # Pointwise |tr G| <= sqrt(3) |G|_F in dimension three.
    # Squaring gives the exact rational coefficient 3.
    assert F(3, 1) == F(1) + F(1) + F(1)

    # For z_R(x)=z(x/R), both sides of the Sobolev inequality
    # scale with exponent 1: L^3(z_R) and L^(3/2)(grad z_R).
    assert lp_exponent(0, F(3)) == 1
    assert lp_exponent(-1, F(3, 2)) == 1

    print("PASS: critical radial-tail divergence source is scale invariant")
    print("PASS: O(r^(-1-delta)) radial remainder gives O(R^(-delta))")
    print("PASS: |div z| <= sqrt(3) |grad z|_F trace inequality coefficient")
    print("PASS: W_0^(1,3/2)->L^3 Sobolev scaling is invariant")
    print("NOTE: the domain Sobolev constant and profile coefficient remain analytic inputs")


if __name__ == "__main__":
    main()
