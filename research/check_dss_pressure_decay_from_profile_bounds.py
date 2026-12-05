#!/usr/bin/env python3
"""Exact exponent/cancellation bookkeeping for the DSS pressure-decay lemma.

This checker does not prove the singular-integral estimate or the PDE
hypotheses; those are established analytically in the companion note.
"""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    # W ~ r^-1, grad W ~ r^-2, grad^2 W ~ r^-3.
    w = F(-1)
    dw = F(-2)
    d2w = F(-3)

    # F = W.grad W and grad F = grad W.grad W + W.grad^2 W.
    f = w + dw
    grad_f_1 = dw + dw
    grad_f_2 = w + d2w
    require(f == F(-3), "F must decay like r^-3")
    require(grad_f_1 == F(-4) and grad_f_2 == F(-4),
            "grad F must decay like r^-4")

    # The centered-ball flux of W_i W_j is R^2 * (R^-1)^2 = O(1).
    ball_flux_exponent = F(2) + 2 * w
    require(ball_flux_exponent == 0,
            "divergence structure must give a bounded centered-ball moment")

    # Hessian of Newtonian potential: K ~ r^-3, grad K ~ r^-4.
    kernel = F(-3)
    grad_kernel = F(-4)
    require(grad_kernel == kernel - 1,
            "kernel derivative degree is inconsistent")

    # Near region: R^-4 * integral_0^R rho^(-3+1+2) d rho = R^-3.
    near_radial_power = kernel + 1 + 2
    near_integral_power = near_radial_power + 1
    near_total_power = F(-4) + near_integral_power
    require(near_radial_power == 0 and near_integral_power == 1,
            "near-region radial integral must grow linearly in R")
    require(near_total_power == F(-3),
            "near-region contribution must be O(R^-3)")

    # Inner Taylor remainder: R^-4 * integral_0^R r*F(r)*r^2 dr.
    inner_radial_power = F(1) + f + F(2)
    inner_integral_power = inner_radial_power + 1
    inner_total_power = F(-4) + inner_integral_power
    require(inner_radial_power == 0 and inner_integral_power == 1,
            "inner first-moment integral must be O(R)")
    require(inner_total_power == F(-3),
            "inner Taylor remainder must be O(R^-3)")

    # Inner constant term: K(x) times the bounded integral of F over B_R.
    require(kernel + ball_flux_exponent == F(-3),
            "inner constant term must be O(R^-3)")

    # Outer shell: kernel * F * volume = R^-3 * R^-3 * R^3.
    outer_shell_power = kernel + f + F(3)
    require(outer_shell_power == F(-3),
            "outer shell contribution must be O(R^-3)")

    # Far field: integral_R^infty r^(-3) r^(-3) r^2 dr = O(R^-3).
    far_integrand_power = kernel + f + F(2)
    far_tail_power = far_integrand_power + 1
    require(far_integrand_power == F(-4) and far_tail_power == F(-3),
            "far-field tail must be O(R^-3)")

    # Integrating |grad q| <= C r^-3 radially gives q-c = O(r^-2).
    pressure_tail_power = F(-3) + 1
    require(pressure_tail_power == F(-2),
            "pressure tail must decay like r^-2")

    # Spherical mean of 3 theta_i theta_j - delta_ij vanishes.
    angular_mean_coefficient = 3 * F(1, 3) - 1
    require(angular_mean_coefficient == 0,
            "Hessian kernel must have zero spherical mean")

    print("PASS: F and grad-F decay exponents")
    print("PASS: divergence-free centered-ball moment is uniformly bounded")
    print("PASS: Hessian kernel degree and zero spherical mean")
    print("PASS: near, inner, outer-shell and far-field terms are O(R^-3)")
    print("PASS: pressure normalization tail is O(R^-2)")


if __name__ == "__main__":
    main()
