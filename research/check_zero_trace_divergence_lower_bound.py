#!/usr/bin/env python3
"""Exact checks for the radial-cutoff negative-Sobolev lower bound.

The script checks polynomial identities, scaling powers, and the explicit
coarse degree-one test-function bound. It does not verify an actual DSS
profile or a Navier-Stokes theorem.
"""
from fractions import Fraction as F
from math import pi, sqrt


def derivative(poly):
    return [F(k) * poly[k] for k in range(1, len(poly))]


def multiply_poly(left, right):
    out = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def integrate_zero_one(poly):
    return sum((c / F(k + 1) for k, c in enumerate(poly)), F(0))


def evaluate(poly, x):
    value = F(0)
    for coefficient in reversed(poly):
        value = value * x + coefficient
    return value


def main():
    # Quintic transition chi(t)=1-10t^3+15t^4-6t^5.
    chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
    chi_p = derivative(chi)
    chi_pp = derivative(chi_p)
    assert chi_p == [F(0), F(0), F(-30), F(60), F(-30)]
    assert chi_pp == [F(0), F(-60), F(180), F(-120)]
    assert evaluate(chi, F(0)) == 1
    assert evaluate(chi, F(1)) == 0
    assert evaluate(chi_p, F(0)) == evaluate(chi_p, F(1)) == 0

    # Exact radial pairing integral: integral_0^1 (1+t)|chi'|^2 dt = 15/7.
    radial_pairing = integrate_zero_one(
        multiply_poly([F(1), F(1)], multiply_poly(chi_p, chi_p))
    )
    assert radial_pairing == F(15, 7)

    # For phi=omega_3, integral_{S^2} phi^2 d omega = 4*pi/3.
    # Leading radial coefficient is A_r=2 phi, so pairing coefficient is
    # 2*(15/7)*(4/3)*pi = (40/7)*pi.
    pairing_pi_coefficient = F(2) * radial_pairing * F(4, 3)
    assert pairing_pi_coefficient == F(40, 7)

    # Pointwise gradient bound:
    # |chi'| <= 15/8; |chi''| <= 15; s^-2 <= 1;
    # |phi| <= 1; |grad_S phi| <= 1.
    chi_prime_sup = F(15, 8)
    chi_second_sup = F(15)
    bracket_bound = chi_second_sup**2 + chi_prime_sup**2
    assert bracket_bound == F(14625, 64)

    # The annulus volume is <= 16*pi*R^3, so
    # ||grad psi_R||_(3/2) <= R*(16*pi)^(2/3)*sqrt(14625/64).
    # Dividing the exact pairing (40*pi/7)*R yields the bound below.
    lower_bound_coefficient = (
        F(64, 21) / (sqrt(65) * (16 ** (2 / 3))) * (pi ** (1 / 3))
    )
    assert lower_bound_coefficient > 0

    # Pairing and test-gradient norms both scale like R; their ratio is R^0.
    source_amplitude_power = F(-2)
    test_amplitude_power = F(0)
    pairing_power = source_amplitude_power + test_amplitude_power + F(3)
    gradient_power = test_amplitude_power - F(1) + F(2)
    assert pairing_power == 1
    assert gradient_power == 1
    assert pairing_power - gradient_power == 0

    # The general dual estimate is ||z||_3 >= ||div z||_{dot W^{-1,3}}.
    # This check records only that the explicit test has a positive bound.
    print("PASS: quintic cutoff polynomial and endpoint values")
    print("PASS: exact radial pairing integral = 15/7")
    print("PASS: degree-one pairing coefficient = 40*pi/7")
    print("PASS: pointwise gradient bracket bound = 14625/64")
    print("PASS: explicit negative-Sobolev lower-bound coefficient is positive")
    print("PASS: pairing/test-gradient scaling ratio is independent of R")
    print("LIMIT: no actual profile tail or Navier-Stokes theorem is verified")


if __name__ == "__main__":
    main()
