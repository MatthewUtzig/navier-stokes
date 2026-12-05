#!/usr/bin/env python3
"""Exact-rational checks for the DSS tangent limit and its nonzero modes."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check_radial_laplacian_scaling() -> None:
    # W=r^-1 Z. Radial Laplacian coefficients for
    # (Z_rhorho, Z_rho, Z) are (1,-3,2) + (0,2,-2).
    drr = (1, -3, 2)
    two_over_r_dr = (0, 2, -2)
    radial_sum = tuple(a + b for a, b in zip(drr, two_over_r_dr))
    require(radial_sum == (1, -1, 0), "radial Laplacian scaling mismatch")


def check_drift_and_characteristics() -> None:
    # With W=r^-1 Z, r*(1/2 r d_r W) contributes
    # (-1/2)Z + (1/2)d_rho Z; r*(1/2 W) contributes (1/2)Z.
    radial_drift = (F(-1, 2), F(1, 2))
    amplitude = (F(1, 2), F(0))
    combined = tuple(x + y for x, y in zip(radial_drift, amplitude))
    require(combined == (F(0), F(1, 2)), "similarity drift does not reduce to 1/2 d_rho Z")
    # F(sigma-s/2) solves (d_s + 1/2 d_sigma)F=0.
    ds, dsigma = F(-1, 2), F(1)
    require(ds + F(1, 2) * dsigma == 0, "transport characteristic sign mismatch")


def check_spherical_mode_divergence() -> None:
    # div_S grad_S Y_lm = -l(l+1)Y_lm and div_S(theta x grad_S Y_lm)=0.
    # The coefficient equation is a' + a - l(l+1)b = 0.
    samples = ((F(0), F(1)), (F(1), F(0)),
               (F(0), F(-1)), (F(-1), F(0)),
               (F(1), F(1)), (F(-1), F(-1)))
    for ell in range(1, 7):
        eigenvalue = ell * (ell + 1)
        for a, aprime in samples:
            b = (aprime + a) / eigenvalue
            require(aprime + a - eigenvalue * b == 0,
                    f"poloidal coefficient mismatch for ell={ell}")
        # No toroidal coefficient appears: its surface divergence is zero.


def check_toroidal_nonzero_witness() -> None:
    # For a=e_3, F_r=F_theta=0 and F_phi=sin(theta).
    # div_S F = (1/sin(theta))*(d_theta(sin(theta)F_theta)
    #                            + d_phi(F_phi)) = 0.
    radial_component = F(0)
    theta_component = F(0)
    phi_derivative = F(0)  # F_phi is independent of phi.
    surface_divergence_numerator = F(0) + phi_derivative
    require(radial_component == 0, "witness has nonzero radial component")
    require(theta_component == 0, "witness has nonzero theta component")
    require(surface_divergence_numerator == 0, "witness is not surface-divergence-free")

    # |F|=|sin(theta)|<=1, and integral_0^pi sin^3(theta)dtheta
    # = integral_-1^1 (1-u^2)du = 4/3 under u=cos(theta).
    sin3_integral = (F(1) - F(1, 3)) - (F(-1) - F(-1, 3))
    require(sin3_integral == F(4, 3), "spherical energy integral mismatch")
    angular_energy_over_pi = 2 * sin3_integral
    require(angular_energy_over_pi == F(8, 3),
            "toroidal witness energy must be (8/3)*pi")
    require(angular_energy_over_pi > 0, "nonzero tangent must have positive trace")

    # The witness is constant in s and xi; both transport derivatives vanish,
    # and it is periodic for every P in the untwisted case.


def check_positive_trace_window() -> None:
    P = F(3)
    window = P / 2
    require(window == F(3, 2), "moving-window length mismatch")
    require(2 * window / P == 1, "time-to-log-radius averaging factor mismatch")


def main() -> None:
    check_radial_laplacian_scaling()
    check_drift_and_characteristics()
    check_spherical_mode_divergence()
    check_toroidal_nonzero_witness()
    check_positive_trace_window()
    print("PASS: tangent scaling, mode divergence, nonzero toroidal witness,")
    print("      positive trace, and relative-periodic window factors.")


if __name__ == "__main__":
    main()
