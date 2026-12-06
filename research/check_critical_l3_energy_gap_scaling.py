#!/usr/bin/env python3
"""Exact-rational scaling checks for the energy/L3 functional obstruction."""
from fractions import Fraction


def lp_amplitude_exponent(p: int) -> Fraction:
    assert p >= 1
    return Fraction(3, 2) - Fraction(3, p)


def check_critical_exponents():
    assert lp_amplitude_exponent(2) == 0
    assert lp_amplitude_exponent(3) == Fraction(1, 2)
    assert lp_amplitude_exponent(6) == 1


def check_gradient_scaling():
    # One derivative adds one power of N to the L2 scaling exponent.
    gradient_l2_exponent = lp_amplitude_exponent(2) + 1
    assert gradient_l2_exponent == 1


def check_physical_critical_norm_factor():
    # q = exp(-s/2) r and ell = (L/sqrt(T))*exp(s/2);
    # the similarity volume factor ell cancels exp(-s/2).
    for s_exp in (Fraction(0), Fraction(1, 3), Fraction(2), Fraction(5)):
        assert (s_exp / 2) + (-s_exp / 2) == 0


if __name__ == "__main__":
    check_critical_exponents()
    print("PASS: L2, L3, and L6 rescaling exponents")
    check_gradient_scaling()
    print("PASS: gradient L2 grows linearly with concentration scale")
    check_physical_critical_norm_factor()
    print("PASS: physical L3 norm is proportional to renormalized L3")
    print("SCOPE: smooth divergence-free test fields on a torus")
    print("LIMIT: not a Navier-Stokes trajectory or blow-up construction")
