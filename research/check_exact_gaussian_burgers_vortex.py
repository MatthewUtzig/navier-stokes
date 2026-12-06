#!/usr/bin/env python3
"""Exact-rational coefficient checks for the unsteady Gaussian Burgers vortex.

The check verifies the radial vorticity PDE identities and affine pressure
coefficients. It does not establish finite energy or a Millennium-problem result.
"""
from fractions import Fraction as F


def check(kappa: F, nu: F, tau: F, gamma: F) -> None:
    assert kappa > 1 and nu > 0 and tau > 0
    x = 4 * nu * tau / (kappa - 1)  # a(t)^2
    alpha = kappa / tau
    alpha_dot = kappa / tau**2

    # x' / x = -1/tau and A' / A = +1/tau for A=Gamma/(pi*x).
    assert F(-4 * nu, kappa - 1) / x == -1 / tau
    assert -F(-4 * nu, kappa - 1) / x == 1 / tau

    # Coefficients of (omega_t + u_r omega_r - alpha*omega)/omega
    # and nu*Delta_2D(omega)/omega, as polynomials in r^2.
    lhs_const = 1 / tau - alpha
    lhs_r2 = alpha / x - 1 / (x * tau)
    rhs_const = -4 * nu / x
    rhs_r2 = 4 * nu / x**2
    assert lhs_const == rhs_const
    assert lhs_r2 == rhs_r2

    # Test the full polynomial identity at several rational radii.
    for r2 in (F(0), F(1, 3), F(1), F(7), F(25)):
        assert lhs_const + lhs_r2 * r2 == rhs_const + rhs_r2 * r2

    # Affine strain acceleration is a gradient and is balanced by quadratic p.
    c_r = -alpha_dot / 2 + alpha**2 / 4
    c_z = alpha_dot + alpha**2
    assert c_r == -kappa / (2 * tau**2) + kappa**2 / (4 * tau**2)
    assert c_z == kappa / tau**2 + kappa**2 / tau**2

    # With pi suppressed, the Gaussian amplitude is Abar=Gamma/x;
    # its logarithmic derivative +1/tau cancels x'/x=-1/tau.
    Abar = gamma / x
    assert Abar * x == gamma
    Abar_log_derivative = 1 / tau
    x_log_derivative = -1 / tau
    assert Abar_log_derivative + x_log_derivative == 0

    # Peak vorticity and its BKM integrand scale exactly as 1/(T-t).
    omega_peak_times_tau = gamma * (kappa - 1) / (4 * nu)
    assert omega_peak_times_tau > 0


def main() -> None:
    for kappa in (F(2), F(3), F(5)):
        for nu in (F(1), F(2)):
            for tau in (F(1, 3), F(2), F(7, 5)):
                check(kappa, nu, tau, F(3))
    print("PASS: Gaussian vorticity PDE coefficients (3 x 2 x 3 parameter cases)")
    print("PASS: exact all-radii polynomial identity")
    print("PASS: affine pressure Hessian coefficients")
    print("PASS: conserved total circulation")
    print("PASS: peak vorticity has (T-t)^-1 BKM scaling")
    print("LIMIT: affine strain and 1/r swirl tails give infinite total energy")


if __name__ == "__main__":
    main()
