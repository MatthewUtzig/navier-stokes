#!/usr/bin/env python3
"""Exact-rational and analytic-formula checks for a localized strain/swirl model.

The rational checks validate algebraic identities. The vorticity residual sample
is a floating-point diagnostic. This program is not a PDE solver or blow-up proof.
"""
from __future__ import annotations

from fractions import Fraction as Q
import math


def divergence_factor(X: Q, Y: Q) -> Q:
    """Divergence divided by sigma*G for the Gaussian streamfunction field."""
    A = 1 - 2 * Y
    B = 1 - X
    return -A * (1 - 2 * X) / 2 - A / 2 + B * A


def swirl_viscous_factor(alpha: Q, beta: Q) -> Q:
    """Core coefficient C in the azimuthal viscous residual."""
    return 1 - 2 * alpha**4 + 2 * alpha**2 + beta**2


def swirl_strain_factor(alpha: Q) -> Q:
    """Core coefficient D multiplying the meridional strain."""
    return 1 - 2 * alpha**2


def core_swirl_residual(lambda_: Q, mu: Q, eta: Q,
                        alpha: Q, beta: Q) -> Q:
    """F_theta/(nu*c*a^-3*exp(-alpha^2)) at r=a,z=0.

    lambda=-a*a_dot/nu, mu=sigma*a^2/nu, eta=exp(-a^2/S^2).
    """
    return (
        swirl_strain_factor(alpha) * (lambda_ / 2 - mu * eta / 4)
        + swirl_viscous_factor(alpha, beta)
    )


def required_strain(lambda_: Q, eta: Q,
                    alpha: Q, beta: Q) -> Q:
    """mu required to make the core swirl residual zero, when D>0."""
    D = swirl_strain_factor(alpha)
    if D <= 0 or eta <= 0:
        raise ValueError("need D>0 and eta>0")
    C = swirl_viscous_factor(alpha, beta)
    return 4 * (lambda_ / 2 + C / D) / eta


def meridional_energy_coefficient(kappa_s: Q, kappa_h: Q) -> Q:
    """E_m/(pi*sqrt(pi/2)*sigma^2*a^5) for S=kappa_s*a,H=kappa_h*a."""
    return 3 * kappa_s**4 * kappa_h / 128 + kappa_s**2 * kappa_h**3 / 32


def vorticity_residual_dimensionless(
    rho: float, zeta: float, kappa_s: float, kappa_h: float,
    kappa_r: float, kappa_l: float, mu: float, lambda_: float,
    gamma: float,
) -> float:
    """Pressure-free theta-vorticity residual for the self-similar ansatz.

    It evaluates the exact similarity-variable formula analytically, using
    closed-form derivatives of Omega_theta; no finite differences are used.
    """
    X = rho * rho / (kappa_s * kappa_s)
    Y = zeta * zeta / (kappa_h * kappa_h)
    G = math.exp(-X - Y)
    A = 1.0 - 2.0 * Y
    B = 1.0 - X
    Qv = (3.0 - 2.0 * Y) / (kappa_h * kappa_h) + 2.0 * (2.0 - X) / (kappa_s * kappa_s)

    Hr = Qv - 4.0 * rho * rho / kappa_s**4 - 2.0 * rho * rho * Qv / kappa_s**2
    Hz = Qv - 4.0 * zeta * zeta / kappa_h**4 - 2.0 * zeta * zeta * Qv / kappa_h**2
    Hr_r = -12.0 * rho / kappa_s**4 - 4.0 * rho * Qv / kappa_s**2 + 8.0 * rho**3 / kappa_s**6
    Hz_z = -12.0 * zeta / kappa_h**4 - 4.0 * zeta * Qv / kappa_h**2 + 8.0 * zeta**3 / kappa_h**6

    omega = mu * rho * zeta * G * Qv
    omega_r = mu * zeta * G * Hr
    omega_z = mu * rho * G * Hz
    omega_rr = mu * zeta * G * (Hr_r - 2.0 * rho * Hr / kappa_s**2)
    omega_zz = mu * rho * G * (Hz_z - 2.0 * zeta * Hz / kappa_h**2)
    lap_omega = omega_rr + omega_r / rho + omega_zz - omega / (rho * rho)

    u_r = -mu * rho * G * A / 2.0
    u_z = mu * zeta * G * B
    v_theta = gamma * rho / (1.0 + rho * rho) * math.exp(
        -rho * rho / kappa_r**2 - zeta * zeta / kappa_l**2
    )
    v_theta_z = -2.0 * zeta * v_theta / kappa_l**2

    return (
        2.0 * lambda_ * omega
        + lambda_ * (rho * omega_r + zeta * omega_z)
        + u_r * omega_r + u_z * omega_z
        - u_r * omega / rho
        - lap_omega
        - 2.0 * v_theta * v_theta_z / rho
    )

def verify() -> dict:
    checks: dict[str, bool] = {}

    checks["streamfunction_velocity_is_exactly_divergence_free"] = all(
        divergence_factor(X, Y) == 0
        for X in (Q(0), Q(1, 10), Q(1, 4), Q(1), Q(3, 2))
        for Y in (Q(0), Q(1, 7), Q(1, 3), Q(1), Q(2))
    )

    alpha, beta, eta, lambda_ = Q(1, 4), Q(1, 4), Q(9, 10), Q(1)
    mu = required_strain(lambda_, eta, alpha, beta)
    checks["required_strain_zeros_core_swirl_residual"] = (
        core_swirl_residual(lambda_, mu, eta, alpha, beta) == 0
    )

    # Material matching: a_dot=u_r(a,0) gives lambda=mu*eta/2.
    # The transport/stretching terms then cancel, leaving the positive
    # viscous coefficient C.
    C = swirl_viscous_factor(alpha, beta)
    checks["material_matched_core_keeps_positive_viscous_residual"] = (
        core_swirl_residual(mu * eta / 2, mu, eta, alpha, beta) == C
        and C >= 1
    )

    checks["localized_strain_energy_coefficient_exact"] = (
        meridional_energy_coefficient(Q(4), Q(4)) == Q(56)
    )

    # Representative self-similar profile sample. All cutoffs are 4 core
    # radii; eta=exp(-1/16), lambda=1, and mu is chosen by core balance.
    ks = kh = kr = kl = 4.0
    lam = 1.0
    alpha_f = 1.0 / kr
    beta_f = 1.0 / kl
    eta_f = math.exp(-1.0 / (ks * ks))
    C_f = 1.0 - 2.0 * alpha_f**4 + 2.0 * alpha_f**2 + beta_f**2
    D_f = 1.0 - 2.0 * alpha_f**2
    mu_f = 4.0 * (lam / 2.0 + C_f / D_f) / eta_f
    sample = vorticity_residual_dimensionless(
        1.0, 0.5, ks, kh, kr, kl, mu_f, lam, 1.0
    )
    reflected = vorticity_residual_dimensionless(
        1.0, -0.5, ks, kh, kr, kl, mu_f, lam, 1.0
    )
    center = vorticity_residual_dimensionless(
        1.0, 0.0, ks, kh, kr, kl, mu_f, lam, 1.0
    )
    checks["vorticity_residual_is_odd_in_z"] = math.isclose(
        sample, -reflected, rel_tol=1e-12, abs_tol=1e-12
    )
    checks["vorticity_residual_vanishes_on_midplane"] = math.isclose(
        center, 0.0, rel_tol=0.0, abs_tol=1e-12
    )
    checks["representative_profile_fails_pressure_free_vorticity_equation"] = (
        abs(sample) > 1.0
    )

    if not all(checks.values()):
        raise AssertionError(checks)

    return {
        "schema": "navier_stokes.localized_meridional_strain_core_balance.v1",
        "checks": checks,
        "sample": {
            "kappa_s": 4,
            "kappa_h": 4,
            "kappa_r": 4,
            "kappa_l": 4,
            "lambda": lam,
            "mu_core_balance": mu_f,
            "gamma": 1,
            "rho": 1,
            "zeta": 0.5,
            "dimensionless_pressure_free_vorticity_residual": sample,
        },
        "scope": "exact rational identities plus one analytic-derivative float diagnostic",
        "not_verified": [
            "vanishing of the full spatial residual",
            "existence of an unforced solution matching the ansatz",
            "pressure-Poisson closure for the localized strain",
            "any finite-time blow-up theorem",
        ],
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), indent=2, sort_keys=True))
