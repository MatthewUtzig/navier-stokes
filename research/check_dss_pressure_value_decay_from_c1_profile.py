#!/usr/bin/env python3
"""Exact-rational exponent checks for C1-only canonical pressure decay.

This checks the radial powers and integrability ledger, not the singular-
integral proof or the Navier-Stokes hypotheses.
"""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    velocity = F(-1)
    grad_velocity = F(-2)
    nonlinear = velocity + grad_velocity
    kernel = F(-2)          # J = grad Newtonian potential
    grad_kernel = F(-3)

    require(nonlinear == F(-3), "W.grad(W) must decay like r^-3")
    require(grad_kernel == kernel - 1,
            "the first derivative of J must decay like r^-3")

    # The centered-ball flux R^2 * |W|^2 is uniformly bounded.
    ball_moment = F(2) + 2 * velocity
    require(ball_moment == 0, "divergence-free ball moment must be O(1)")

    # J is locally integrable: |J| r^2 dr has radial power zero.
    local_radial_power = kernel + F(2)
    require(local_radial_power == 0 and local_radial_power > -1,
            "the pressure kernel must be locally integrable")

    # Near region: R^-3 * integral_0^R rho^(-2+2) d rho = R^-2.
    near_integrand_power = kernel + F(2)
    near_integral_power = near_integrand_power + 1
    near_total = nonlinear + near_integral_power
    require(near_integral_power == 1 and near_total == F(-2),
            "near contribution must be O(R^-2)")

    # Inner constant term: J(x) times the bounded centered-ball moment.
    require(kernel + ball_moment == F(-2),
            "inner constant term must be O(R^-2)")

    # Inner Taylor remainder: R^-3 * integral r*F(r)*r^2 dr.
    inner_radial_power = F(1) + nonlinear + F(2)
    inner_integral_power = inner_radial_power + 1
    inner_total = grad_kernel + inner_integral_power
    require(inner_radial_power == 0 and inner_integral_power == 1,
            "inner first-moment integral must grow like R")
    require(inner_total == F(-2),
            "inner Taylor remainder must be O(R^-2)")

    # Outer shell: J * F * volume.
    shell_total = kernel + nonlinear + F(3)
    require(shell_total == F(-2), "outer shell must be O(R^-2)")

    # Far tail: integrate r^(-2) r^(-3) r^2 dr from R to infinity.
    far_integrand_power = kernel + nonlinear + F(2)
    far_integral_power = far_integrand_power + 1
    require(far_integrand_power == F(-3)
            and far_integral_power == F(-2),
            "far contribution must be O(R^-2)")

    # Pressure flux: q * W * surface area.
    pressure_flux_power = F(-2) + velocity + F(2)
    require(pressure_flux_power == F(-1),
            "spherical pressure flux must decay like R^-1")

    print("PASS: nonlinear source and centered-ball moment")
    print("PASS: local kernel integrability")
    print("PASS: near, inner, outer-shell and far contributions are O(R^-2)")
    print("PASS: spherical pressure flux is O(R^-1)")
    print("SCOPE: exponent ledger only; analytic convolution estimates are in the note")


if __name__ == "__main__":
    main()
