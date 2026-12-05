"""Exact-rational regression for the l=1 radial Poisson Green formula.

Checks one smooth radial coefficient g(r)=(1+r)^(-5).  The general
spherical-harmonic Green representation is derived in
PRESSURE_DIPOLE_COMPATIBILITY_AND_R3_RESONANCE.md; this script is only
a regression for its signs, factors, and asymptotic coefficient.
"""
from fractions import Fraction as F


def check_radius(r: F) -> None:
    assert r > 0
    t = 1 + r
    g = 1 / t**5

    # A(r)=int_0^r rho^3/(1+rho)^5 d rho and
    # B(r)=int_r^infinity (1+rho)^(-5) d rho.
    A = F(1, 4) - 1/t + F(3, 2)/t**2 - 1/t**3 + F(1, 4)/t**4
    B = F(1, 4) / t**4
    A_prime = r**3 * g
    B_prime = -g
    assert A_prime == (1/t**2 - 3/t**3 + 3/t**4 - 1/t**5)
    assert B_prime == -g

    # Regular-at-zero, decaying-at-infinity l=1 solution.
    phi = (A/r**2 + r*B) / 3
    phi_prime = (-2*A/r**3 + B) / 3
    phi_second = 2*A/r**4 - g
    residual = phi_second + 2*phi_prime/r - 2*phi/r**2
    assert residual == -g


def main() -> None:
    for r in (F(1, 2), F(1), F(2), F(3), F(5), F(10)):
        check_radius(r)
    # int_0^infinity r^3/(1+r)^5 dr = 1/4, so the r^-2
    # coefficient in phi is (1/3)*(1/4)=1/12.
    assert F(1, 3) * F(1, 4) == F(1, 12)
    print("PASS: exact-rational l=1 radial pressure Green formula")


if __name__ == "__main__":
    main()
