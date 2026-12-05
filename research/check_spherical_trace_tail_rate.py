#!/usr/bin/env python3
"""Exact-rational regression for the corrected DSS finite-part trace law."""

from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check_case(
    nu: F, g_inf: F, c_g: F, c_r: F, limit: F
) -> None:
    c_fp = 2 * nu * c_g + c_r / 2
    c_trace = 6 * nu * c_g + F(3, 2) * c_r

    for radius in (F(2), F(5), F(11), F(100)):
        for eta in (-c_fp, F(0), c_fp):
            for gamma in (F(0), c_g):
                for rho in (-c_r, F(0), c_r):
                    # Correct finite part: E = L R + 4 nu G_inf + eta/R.
                    energy = limit * radius + 4 * nu * g_inf + eta / radius
                    gradient_energy = g_inf - gamma / radius
                    remainder = rho / radius

                    require(gradient_energy >= 0,
                            "synthetic G(R) must be nonnegative")
                    trace = (
                        energy - 4 * nu * gradient_energy - remainder
                    ) / radius
                    trace_exact = (
                        limit + (eta + 4 * nu * gamma - rho) / radius**2
                    )

                    require(trace == trace_exact,
                            "exact trace decomposition mismatch")
                    require(
                        abs(energy - limit * radius - 4 * nu * g_inf)
                        <= c_fp / radius,
                        "finite-part remainder exceeds C_FP/R",
                    )
                    require(
                        abs(trace - limit) <= c_trace / radius**2,
                        "spherical-trace error exceeds C_S/R^2",
                    )

    if limit > 0:
        radius = F(1)
        while radius**2 * limit < 2 * c_trace:
            radius += 1
        for eta in (-c_fp, F(0), c_fp):
            for gamma in (F(0), c_g):
                for rho in (-c_r, F(0), c_r):
                    energy = limit * radius + 4 * nu * g_inf + eta / radius
                    gradient_energy = g_inf - gamma / radius
                    remainder = rho / radius
                    trace = (
                        energy - 4 * nu * gradient_energy - remainder
                    ) / radius
                    require(trace >= limit / 2,
                            "large-radius trace lower bound failed")


def check_zero_trace_sign_regression() -> None:
    # L=0 is compatible with E(R) -> +4 nu G_inf >= 0.
    nu = F(1)
    g_inf = F(3, 2)
    energy_limit = 4 * nu * g_inf
    require(energy_limit == 6, "wrong zero-trace finite-part constant")
    require(energy_limit >= 0,
            "zero trace must not imply negative limiting energy")
    # This explicitly prevents the false inference G_inf=0 from E>=0.


def main() -> None:
    check_case(F(1), F(3, 2), F(1, 5), F(2, 5), F(2))
    check_case(F(2, 3), F(7, 4), F(1, 7), F(3, 8), F(5, 4))
    check_case(F(1), F(1), F(0), F(1, 3), F(0))
    check_zero_trace_sign_regression()
    print("PASS: corrected finite-part sign and spherical-trace bounds")


if __name__ == "__main__":
    main()
