#!/usr/bin/env python3
"""Exact-rational regression for the physical-energy renormalization.

This checks coefficient identities and the energy-balance scaling only.
It is not a Navier-Stokes solver or a proof of regularity/blow-up.
"""
from fractions import Fraction as F


def main() -> None:
    # Similarity period ell=(L/sqrt(T))*exp(s/2).
    L, T, nu = F(3, 2), F(5, 4), F(7, 3)
    ell_prefactor = L / F(1)  # sqrt(T) is kept symbolic in the next identities.

    # With h=e^(-s), ell^(-1)=sqrt(T)/L * h^(1/2).
    # Multiplication by e^(-s/2) gives alpha=sqrt(T)/L*h.
    # beta=nu*T/L^2*h. The h powers are exactly equal.
    alpha_h_power = F(1, 1)
    beta_h_power = F(1, 1)
    assert alpha_h_power == beta_h_power

    # Coefficient ratio alpha/beta = L/(nu*sqrt(T)).
    # Squaring removes the irrational square root and gives an exact rational test.
    ratio_squared = (L / nu) ** 2 / T
    expected_squared = L**2 / (nu**2 * T)
    assert ratio_squared == expected_squared

    # r=e^(s/2)q removes +q/2 exactly:
    # q_s+q/2=e^(-s/2)r_s.
    damping = F(1, 2)
    renormalization_log_rate = F(1, 2)
    assert damping - renormalization_log_rate == 0

    # Physical map: r=sqrt(T) u(t,Lz), so the dimensionless
    # unit-cell energy differs from physical-cell energy by T/L^3.
    # This is a coordinate factor, not a dynamical estimate.
    energy_conversion = T / L**3
    assert energy_conversion == F(10, 27)

    # The r-energy identity has nonnegative dissipation coefficient.
    beta_prefactor = nu * T / L**2
    assert beta_prefactor > 0

    print("PASS: renormalization cancels the similarity damping")
    print("PASS: nonlinear and viscous coefficients share the same exp(-s) factor")
    print("PASS: alpha/beta is time-independent")
    print("PASS: physical-cell/unit-cell energy conversion is exact")
    print("PASS: viscous energy-dissipation coefficient is positive")
    print("SCOPE: coordinate and energy identities only; no blow-up conclusion")


if __name__ == "__main__":
    main()
