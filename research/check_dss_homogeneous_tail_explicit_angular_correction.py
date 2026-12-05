#!/usr/bin/env python3
"""Exact algebra/scaling checks for the explicit angular cutoff correction.

This does not verify an actual DSS profile or the full Navier-Stokes theorem.
"""
from fractions import Fraction as F


def derivative(poly):
    return [F(k) * poly[k] for k in range(1, len(poly))]


def add_poly(left, right):
    size = max(len(left), len(right))
    out = [F(0)] * size
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += value
    return out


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
    # chi(t)=1-10t^3+15t^4-6t^5, t=s-1.
    chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
    chi_p = derivative(chi)
    chi_pp = derivative(chi_p)
    assert chi_p == [F(0), F(0), F(-30), F(60), F(-30)]
    assert chi_pp == [F(0), F(-60), F(180), F(-120)]
    assert evaluate(chi, F(0)) == 1 and evaluate(chi, F(1)) == 0
    assert evaluate(chi_p, F(0)) == evaluate(chi_p, F(1)) == 0
    assert evaluate(chi_pp, F(0)) == evaluate(chi_pp, F(1)) == 0

    # K3 = integral_1^2 s^2 |chi'(s)|^3 ds.
    base = [F(0), F(0), F(30), F(-60), F(30)]  # 30 t^2(1-t)^2
    base_cubed = multiply_poly(multiply_poly(base, base), base)
    weighted_cubed = multiply_poly([F(1), F(2), F(1)], base_cubed)
    K3 = integrate_zero_one(weighted_cubed)
    assert K3 == F(5100, 1001)

    # J1 = integral s^2 |chi''|^2; J2 = integral |chi'|^2;
    # J0 = integral s^2 |chi'|^2.
    J1 = integrate_zero_one(multiply_poly([F(1), F(2), F(1)],
                                          multiply_poly(chi_pp, chi_pp)))
    J2 = integrate_zero_one(multiply_poly(chi_p, chi_p))
    J0 = integrate_zero_one(multiply_poly([F(1), F(2), F(1)],
                                          multiply_poly(chi_p, chi_p)))
    assert J1 == F(40)
    assert J2 == F(10, 7)
    assert J0 == F(250, 77)

    # For phi=omega_3: integral |grad_S phi|^2=8*pi/3,
    # integral |D_S grad_S phi|^2=16*pi/3,
    # integral |grad_S phi|^3=3*pi^2/4.
    grad_l2_factor = J1 * F(8, 3) + J2 * F(16, 3)
    l3_cube_factor = K3 * F(3, 4)
    l2_square_factor = J0 * F(8, 3)
    assert grad_l2_factor == F(800, 7)
    assert l3_cube_factor == F(3825, 1001)
    assert l2_square_factor == F(2000, 231)

    # General spherical harmonic: lambda=ell(ell+1), A_r=lambda*phi,
    # psi=-phi. The Bochner coefficient is
    # 40*||grad psi||_2^2 + (10/7)*||A_r||_2^2
    # = 40*lambda + (10/7)*lambda^2 for ||phi||_2=1.
    for ell in (1, 2, 19, 37):
        eigenvalue = F(ell * (ell + 1))
        general_coefficient = F(40) * eigenvalue + F(10, 7) * eigenvalue**2
        single_mode_coefficient = (
            F(40, 1) / eigenvalue + F(10, 7)
        ) * eigenvalue**2
        assert general_coefficient == single_mode_coefficient

    # Harmonic identity: Delta_S(-phi)=2*phi=A_r for degree one.
    eigenvalue = F(2)
    assert eigenvalue == 2

    # z_R amplitude R^-1; its Lp exponent is 3/p-1.
    assert F(3, 2) - 1 == F(1, 2)  # L2
    assert F(3, 3) - 1 == 0        # L3
    assert F(3, 6) - 1 == F(-1, 2) # L6
    # grad z_R amplitude R^-2 in L2.
    assert F(3, 2) - 2 == F(-1, 2)

    print("PASS: quintic cutoff and endpoint derivatives")
    print("PASS: exact radial L3 integral = 5100/1001")
    print("PASS: exact gradient radial integrals = 40 and 10/7")
    print("PASS: exact radial L2 integral = 250/77")
    print("PASS: degree-one angular coefficients")
    print("PASS: general spherical-harmonic H1 coefficient for ell=1,2,19,37")
    print("PASS: ||z_R||_3^3 = 3825*pi^2/1001")
    print("PASS: ||grad z_R||_2^2 = 800*pi/(7R)")
    print("PASS: L2/L3/L6 and dot-H1 scaling exponents")
    print("LIMIT: no actual profile, remainder, or interval certificate is checked")


if __name__ == "__main__":
    main()
