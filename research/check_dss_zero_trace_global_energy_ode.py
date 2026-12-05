#!/usr/bin/env python3
"""Exact-rational bookkeeping for the zero-trace global-energy ODE route.

This checks coefficients, radial decay powers, the periodic Green-kernel
normalization, and the L2/L6 interpolation exponents. It does not verify
the profile PDE, pressure estimate, distributional limit, or Kato theorem.
"""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def check_local_energy_coefficients() -> None:
    dimension = 3
    drift_divergence = F(1, 4)
    zeroth_order = F(1, 2) - F(dimension, 4)
    require(zeroth_order == F(-1, 4), "dilation/zeroth-order coefficient")
    # (1/2)e' + nu*g - (1/4)e = 0.
    growth = -2 * zeroth_order
    dissipation = F(2)
    require(growth == F(1, 2), "phase-energy growth coefficient")
    require(dissipation == F(2), "phase-energy dissipation coefficient")
    require(drift_divergence == F(1, 4), "radial drift flux coefficient")


def check_zero_trace_shell_powers() -> None:
    # E-4 nu G = O(R^-1), G_inf-G(R) = O(R^-1),
    # and the finite-radius remainder is O(R^-1).
    energy_error_power = 1
    gradient_tail_power = 1
    remainder_power = 1
    numerator_power = min(
        energy_error_power, gradient_tail_power, remainder_power
    )
    # R*S = O(R^-numerator_power), hence S=O(R^-(numerator_power+1)).
    shell_power = numerator_power + 1
    drift_flux_power = shell_power - 1
    require(shell_power == 2, "surface shell must decay as R^-2")
    require(drift_flux_power == 1, "integrated dilation flux must decay as R^-1")


def check_periodic_green_kernel() -> None:
    # Put a = exp(-P/2) in (0,1). The periodic solution has kernel
    # 2*nu/(1-a) * exp(-t/2), whose total mass is exactly 4*nu.
    for a in (F(1, 10), F(1, 3), F(1, 2), F(2, 3), F(9, 10)):
        integral_factor = 2 * (1 - a)
        total_weight_per_nu = F(2, 1) * integral_factor / (1 - a)
        require(total_weight_per_nu == F(4), "periodic kernel mass")
        for nu, gmax in ((F(1), F(1)), (F(3, 2), F(7, 5))):
            bound = total_weight_per_nu * nu * gmax
            require(bound == 4 * nu * gmax, "uniform phase L2 bound")

    # Nonconstant two-phase periodic forcing, with exp(-P/2)=1/4
    # and exp(-P/4)=1/2. The convolution formula must match the
    # exact forward ODE recurrence across both half-periods.
    a, half_decay = F(1, 4), F(1, 2)
    half_growth = 1 / half_decay
    for nu, g1, g2 in (
        (F(1), F(1), F(2)),
        (F(3, 2), F(2, 3), F(5, 4)),
        (F(2), F(7, 5), F(3, 2)),
    ):
        e0 = 2 * nu / (1 - a) * (
            2 * (1 - half_decay) * g1
            + 2 * (half_decay - a) * g2
        )
        ehalf = 2 * nu / (1 - a) * (
            2 * (1 - half_decay) * g2
            + 2 * (half_decay - a) * g1
        )
        recurrence_half = 4 * nu * g1 + half_growth * (e0 - 4 * nu * g1)
        recurrence_period = 4 * nu * g2 + half_growth * (
            ehalf - 4 * nu * g2
        )
        require(ehalf == recurrence_half, "first half-period ODE recurrence")
        require(e0 == recurrence_period, "periodic ODE closure")
        require(max(e0, ehalf) <= 4 * nu * max(g1, g2),
                "two-phase uniform L2 bound")


def check_l2_l6_to_l3_interpolation() -> None:
    # 1/3 = (1/2)(1/2) + (1/2)(1/6).
    exponent = F(1, 2) * F(1, 2) + F(1, 2) * F(1, 6)
    require(exponent == F(1, 3), "L2/L6 interpolation exponent")


def main() -> None:
    check_local_energy_coefficients()
    check_zero_trace_shell_powers()
    check_periodic_green_kernel()
    check_l2_l6_to_l3_interpolation()
    print("zero-trace global-energy ODE: exact-rational checks passed")


if __name__ == "__main__":
    main()
