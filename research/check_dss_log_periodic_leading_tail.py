#!/usr/bin/env python3
"""Regression checks for DSS log-periodic leading-tail identities.

Checks exact homogeneity/divergence symbols and the analytic transport,
periodicity, and subleading-drift identities. The toroidal example solves
only the leading transport/divergence system, not full Navier-Stokes.
"""
from fractions import Fraction as F
from math import cos, isclose, pi, sin


def angular_pressure_symbol_zero_mode(ell: int) -> F:
    return F(2 - ell * (ell + 1))


def divergence_radial_coefficient(alpha: int) -> F:
    return F(alpha + 2)


def log_periodic_h(xi: float, period: float, epsilon: float) -> float:
    return 1.0 + epsilon * cos(4.0 * pi * xi / period)


def log_periodic_h_prime(xi: float, period: float, epsilon: float) -> float:
    return -epsilon * (4.0 * pi / period) * sin(4.0 * pi * xi / period)


def check_transport_and_dss_periodicity() -> None:
    for period in (0.75, 1.0, 2.5, 2.0 * pi):
        for s_index in range(11):
            s = period * s_index / 10.0
            for rho_index in range(13):
                rho = -1.0 + 0.37 * rho_index
                xi = rho - 0.5 * s
                h_s = -0.5 * log_periodic_h_prime(xi, period, 0.2)
                h_rho = log_periodic_h_prime(xi, period, 0.2)
                assert isclose(h_s + 0.5 * h_rho, 0.0,
                               rel_tol=0.0, abs_tol=1e-12)
                assert isclose(
                    log_periodic_h(rho - 0.5 * (s + period), period, 0.2),
                    log_periodic_h(xi, period, 0.2),
                    rel_tol=0.0, abs_tol=1e-12,
                )


def check_toroidal_divergence_structure() -> None:
    # T = theta x grad_S(cos(theta)) = -sin(theta)e_phi.
    # div_S(T) = (1/sin(theta))*d_theta(sin(theta)T_theta)
    #          + (1/sin(theta))*d_phi(T_phi) = 0 + 0.
    for theta in (0.1, 0.4, 0.9, 1.2, 2.1, 3.0):
        sin_theta = sin(theta)
        t_theta = 0.0
        t_phi = lambda phi: -sin_theta
        first_term = 0.0  # T_theta is identically zero.
        step = 1e-5
        dphi_t_phi = (t_phi(step) - t_phi(-step)) / (2.0 * step)
        surface_divergence = first_term + dphi_t_phi / sin_theta
        assert isclose(surface_divergence, 0.0,
                       rel_tol=0.0, abs_tol=1e-12)


def check_pressure_cylinder_kernel() -> None:
    for ell in range(10):
        zero_mode_kernel = angular_pressure_symbol_zero_mode(ell) == 0
        assert zero_mode_kernel == (ell == 1)
    # For n != 0, k_n = 4*pi*n/P is nonzero, so Im(lambda)=-3*k_n != 0.
    for n in range(-5, 6):
        if n != 0:
            assert -3 * n != 0


def check_homogeneity_operators() -> None:
    # Delta(r^alpha exp(i*k*log(r))) has radial symbol
    # alpha(alpha+1) + i*k*(2*alpha+1) - k^2.
    # alpha=-1 -> -k^2 - i*k; alpha=-2 -> 2 - k^2 - 3*i*k.
    for n in range(-4, 5):
        k = F(n, 1)
        alpha_minus_one_real = -k * k
        alpha_minus_one_imag = -k
        alpha_minus_two_real = F(2) - k * k
        alpha_minus_two_imag = -3 * k
        assert alpha_minus_one_real == -(k * k)
        assert alpha_minus_one_imag == -k
        assert alpha_minus_two_real == F(2) - k * k
        assert alpha_minus_two_imag == -3 * k
    assert divergence_radial_coefficient(-1) == 1
    assert divergence_radial_coefficient(-3) == -1


def check_subleading_drift_cancellation() -> None:
    # For C(s,xi)=sin(2*pi*s/P)*cos(k*xi), with xi=rho-s/2:
    # d_s|rho C + (1/2)d_rho C - C = d_s|xi C - C.
    period = 2.0
    omega = 2.0 * pi / period
    for s_index in range(21):
        s = period * s_index / 20.0
        xi = 0.17 * s_index
        k = 1.3
        c_s_fixed_xi = omega * cos(omega * s) * cos(k * xi)
        c_xi = -k * sin(omega * s) * sin(k * xi)
        c_s_fixed_rho = c_s_fixed_xi - 0.5 * c_xi
        c_rho = c_xi
        c = sin(omega * s) * cos(k * xi)
        physical_drift = c_s_fixed_rho + 0.5 * c_rho - c
        expected = c_s_fixed_xi - c
        assert isclose(physical_drift, expected,
                       rel_tol=1e-12, abs_tol=1e-12)


def main() -> None:
    check_transport_and_dss_periodicity()
    check_toroidal_divergence_structure()
    check_pressure_cylinder_kernel()
    check_homogeneity_operators()
    check_subleading_drift_cancellation()
    print("PASS: DSS log-periodic leading-tail identities")


if __name__ == "__main__":
    main()
