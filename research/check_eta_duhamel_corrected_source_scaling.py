#!/usr/bin/env python3
"""Exact-rational audit of 5D eta Duhamel heat exponents."""
from fractions import Fraction as F


def heat_exponent(d: int, source_p: F, target_q: F) -> F:
    return F(1, 2) + F(d, 2) * (1 / source_p - 1 / target_q)


def source_exponent_from_xi(xi_s: F) -> F:
    return xi_s / 2


def gamma_from_xi_s(xi_s: F) -> F:
    return heat_exponent(5, source_exponent_from_xi(xi_s), F(5))


def main() -> None:
    assert gamma_from_xi_s(F(10, 3)) == F(3, 2)
    assert gamma_from_xi_s(F(5, 2)) == F(2)
    assert gamma_from_xi_s(F(5)) == F(1)
    assert gamma_from_xi_s(F(6)) == F(5, 6)
    assert gamma_from_xi_s(F(8)) == F(5, 8)
    # The direct time kernel is integrable iff gamma < 1 iff xi_s > 5.
    for s in (F(5, 2), F(10, 3), F(5)):
        assert gamma_from_xi_s(s) >= 1
    for s in (F(6), F(8), F(10)):
        assert gamma_from_xi_s(s) < 1
    # Scaling of xi_lambda = lambda^2 xi(lambda X) in five dimensions:
    # L^p norm scales as lambda^(2 - 5/p), critical p = 5/2.
    assert F(2) - F(5, 1) / F(5, 2) == 0
    print("PASS: energy-Sobolev xi L^(10/3) gives gamma=3/2")
    print("PASS: scaling-critical xi L^(5/2) gives gamma=2")
    print("PASS: xi L^5 is the logarithmic time-kernel threshold")
    print("PASS: direct heat-kernel time integrability requires xi L^s, s>5")


if __name__ == "__main__":
    main()
