#!/usr/bin/env python3
"""Exact-rational checks for a finite-energy Gaussian vortex-core residual.

This is an algebraic regression checker, not a PDE solver or blow-up proof.
It uses only the Python standard library.
"""
from __future__ import annotations

from fractions import Fraction as Q


def lap_theta_scaled(rho: Q, alpha: Q, beta: Q, zeta: Q) -> Q:
    """Return (a^3/(c exp(-...))) * Delta_theta f.

    rho=r/a, alpha=a/R, beta=a/L, zeta=z/L, for
    f=c*r/(r^2+a^2)*exp(-r^2/R^2-z^2/L^2).
    """
    one = Q(1)
    rho2 = rho * rho
    alpha2 = alpha * alpha
    beta2 = beta * beta
    return (
        -8 * rho / (one + rho2) ** 3
        - 4 * alpha2 * rho * (one - rho2) / (one + rho2) ** 2
        + (
            4 * alpha2**2 * rho2
            - 4 * alpha2
            + 4 * beta2 * zeta * zeta
            - 2 * beta2
        ) * rho / (one + rho2)
    )


def core_laplacian_scaled(alpha: Q, beta: Q) -> Q:
    """Scaled vector Laplacian at r=a,z=0."""
    return -1 + 2 * alpha**4 - 2 * alpha**2 - beta**2


def core_residual_scaled(a_adot: Q, nu: Q, alpha: Q, beta: Q) -> Q:
    """F_theta/(c*a^-3*exp(-a^2/R^2)) at r=a,z=0.

    Here a_adot=a*da/dt. The formula assumes c>0.
    """
    return -a_adot / 2 + nu * (
        1 - 2 * alpha**4 + 2 * alpha**2 + beta**2
    )


def verify() -> dict:
    checks: dict[str, bool] = {}
    checks["generic_laplacian_reduces_to_core_formula"] = all(
        lap_theta_scaled(Q(1), alpha, beta, Q(0))
        == core_laplacian_scaled(alpha, beta)
        for alpha in (Q(0), Q(1, 5), Q(1, 2), Q(1))
        for beta in (Q(1, 7), Q(1, 2), Q(1), Q(2))
    )

    # For R>=a (0<alpha<=1), the core Laplacian is <= -1.
    checks["contracting_core_laplacian_is_negative"] = all(
        core_laplacian_scaled(alpha, beta) <= -1
        for alpha in (Q(1, 10), Q(1, 4), Q(1, 2), Q(1))
        for beta in (Q(1, 10), Q(1, 2), Q(1), Q(3))
    )

    # For da/dt<=0, both the shrinking-core time derivative and
    # -nu*Delta_theta f have the same positive sign at r=a,z=0.
    checks["contracting_core_forcing_residual_exceeds_viscous_floor"] = all(
        core_residual_scaled(a_adot, nu, alpha, beta) >= nu
        for a_adot in (Q(-3), Q(-1), Q(0))
        for nu in (Q(1, 10), Q(1), Q(7, 3))
        for alpha in (Q(1, 10), Q(1, 4), Q(1, 2), Q(1))
        for beta in (Q(1, 10), Q(1, 2), Q(1), Q(3))
    )

    # At the core, f_t = -(c*da/dt)/(2*a^2)*exp(-a^2/R^2).
    checks["core_time_derivative_sign_for_contraction"] = all(
        -a_adot / 2 >= 0 for a_adot in (Q(-3), Q(-1), Q(0))
    )

    # The pressure chosen to cancel radial centripetal acceleration has
    # p_r = c^2*r*exp(-2r^2/R^2-2z^2/L^2)/(r^2+a^2)^2 = f^2/r.
    checks["radial_pressure_balance_factors_match"] = all(
        r / (r * r + a * a) ** 2
        == (r / (r * r + a * a)) ** 2 / r
        for r, a in (
            (Q(1, 3), Q(2, 5)),
            (Q(2), Q(3, 2)),
            (Q(7, 4), Q(1, 5)),
        )
    )

    # p_z = 4*c^2*z/L^2*exp(-2z^2/L^2)*I, with I>0.
    checks["axial_pressure_residual_has_sign_of_z"] = all(
        (z / (L * L) > 0) == (z > 0)
        for z, L in (
            (Q(-3), Q(2)),
            (Q(-1, 3), Q(1, 2)),
            (Q(1), Q(2)),
            (Q(3), Q(1, 2)),
        )
    )

    # On 10a <= r <= R/10 with R >= 100a:
    # r^4/(r^2+a^2)^2 >= (100/101)^2 and
    # exp(-2r^2/R^2) >= 1-2r^2/R^2 >= 0.98.
    # Their product exceeds 0.96, giving J >= 0.96*log(R/(100a)).
    checks["annular_energy_log_lower_bound_constant"] = (
        Q(10000, 10201) * Q(49, 50) > Q(24, 25)
    )

    if not all(checks.values()):
        raise AssertionError(checks)

    return {
        "schema": "navier_stokes.finite_energy_vortex_core_residual.v1",
        "checks": checks,
        "scope": "exact rational algebraic identities and sign checks only",
        "not_verified": [
            "existence of an unforced solution matching the ansatz",
            "global meridional-flow construction",
            "numerical quadrature of the energy integral",
            "any finite-time blow-up theorem",
        ],
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), indent=2, sort_keys=True))
