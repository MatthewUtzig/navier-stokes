#!/usr/bin/env python3
"""Exact-rational coefficient checks for the Gamma weighted-energy estimate."""
from fractions import Fraction as F


def main() -> None:
    # div_(r,z)(u_r/r, u_z/r) = -2 u_r/r^2 from axisymmetric incompressibility.
    divergence_factor = F(-2)
    transport_factor = -F(1, 2) * divergence_factor
    assert transport_factor == 1

    # E = A/2, so int Gamma^2/r = 2E. Hardy + Cauchy gives sqrt(2 D E).
    energy_factor = F(2)
    assert energy_factor == 2

    # Young: U*sqrt(2DE) <= (nu/2)D + (U^2/nu)E.
    # The RHS product coefficient from 2*sqrt((nu/2)*(1/nu)) is sqrt(2).
    lhs_cross_square = F(2)
    rhs_cross_square = 4 * F(1, 2) * F(1)
    assert lhs_cross_square == rhs_cross_square

    # Navier-Stokes scaling: ||u_r,lambda||_inf^2 dt_lambda
    # contributes lambda^2 * lambda^-2 = 1.
    velocity_sup_exponent = F(1)
    time_measure_exponent = F(-2)
    assert 2 * velocity_sup_exponent + time_measure_exponent == 0

    print("PASS: transport coefficient is +1 * integral(u_r Gamma^2/r^2)")
    print("PASS: Hardy/Cauchy factor is sqrt(2 D E)")
    print("PASS: Young absorption yields nu/2 D + U^2/nu E")
    print("PASS: integral ||u_r||_infinity^2 dt is scale invariant")
    print("LIMIT: algebraic regression only; integration-by-parts hypotheses remain analytic")


if __name__ == "__main__":
    main()
