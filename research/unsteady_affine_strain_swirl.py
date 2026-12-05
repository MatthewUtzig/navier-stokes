#!/usr/bin/env python3
"""Exact rational scaling ledger for affine-strain swirl and vorticity.

The analytic reduction is in UNSTEADY_AFFINE_STRAIN_SWIRL.md. This module
checks exponents and pressure coefficients; it is not a PDE solver.
"""
from fractions import Fraction
import json


def Q(value, denominator=None):
    if isinstance(value, Fraction):
        if denominator is not None:
            raise TypeError("denominator must be omitted for Fraction input")
        return value
    return Fraction(value) if denominator is None else Fraction(value, denominator)


def finite_horizon_power(alpha):
    """T-t ~ (1+s)^(1-2 alpha) for b(s)=alpha/(1+s)."""
    return 1 - 2 * Q(alpha)


def nonzero_circulation_vorticity_power(alpha):
    """omega(0,t) ~ (1+s)^(2 alpha-1) for 2D heat mass M != 0."""
    return 2 * Q(alpha) - 1


def zero_circulation_swirl_power(alpha):
    """q(0,t) ~ (1+s)^(2 alpha-2) for integrable 4D heat datum G0."""
    return 2 * Q(alpha) - 2


def gaussian_core_width_regime(mu):
    """Leading delta^2 behavior for sigma(t)=mu/(T-t), assuming positive width."""
    mu = Q(mu)
    if mu < 1:
        return {"kind": "power", "tau_power": str(mu)}
    if mu == 1:
        return {"kind": "log_corrected", "asymptotic": "tau*log(1/tau)"}
    return {"kind": "leray", "tau_power": "1"}


def affine_strain_sigma_prefactor(alpha):
    """sigma(t) = [2 alpha/(2 alpha - 1)]/(T-t), alpha > 1/2."""
    alpha = Q(alpha)
    if alpha <= Q(1, 2):
        raise ValueError("finite physical horizon requires alpha > 1/2")
    return 2 * alpha / (2 * alpha - 1)


def pressure_coefficients(sigma, sigma_dot):
    """p=c_r*r^2 + integral_0^r f(eta)^2/eta d eta + c_z*z^2."""
    sigma, sigma_dot = Q(sigma), Q(sigma_dot)
    return sigma_dot / 4 - sigma * sigma / 8, -(sigma_dot + sigma * sigma) / 2


def constant_b_rates():
    return {
        "strain": "sigma(t)=1/(T-t)",
        "nonzero_circulation_vorticity": "1/((T-t)*log(1/(T-t)))",
        "zero_circulation_swirl_gradient": "1/((T-t)*log(1/(T-t))^2)",
    }


def build_report():
    examples = {}
    for alpha in (Q(3, 5), Q(2, 3), Q(3, 4), Q(1), Q(3, 2)):
        examples[str(alpha)] = {
            "physical_time_power": str(finite_horizon_power(alpha)),
            "nonzero_circulation_vorticity_power": str(
                nonzero_circulation_vorticity_power(alpha)
            ),
            "zero_circulation_swirl_power": str(zero_circulation_swirl_power(alpha)),
            "sigma_prefactor": str(affine_strain_sigma_prefactor(alpha))
            if alpha > Q(1, 2) else None,
        }
    return {
        "schema": "navier_stokes.affine_strain_swirl_heat_audit.v2",
        "constant_b": constant_b_rates(),
        "logarithmic_b_examples": examples,
        "gaussian_core_width": {
            "mu=1/2": gaussian_core_width_regime(Q(1, 2)),
            "mu=1": gaussian_core_width_regime(1),
            "mu=2": gaussian_core_width_regime(2),
        },
        "pressure_coefficients_example_sigma_2_sigma_dot_3": [
            str(v) for v in pressure_coefficients(2, 3)
        ],
        "status": "exact affine-strain model in an infinite-energy class; not finite-energy blow-up",
        "open_obligations": [
            "axial localization preserving divergence-free structure",
            "exact pressure and meridional-equation cutoff residuals",
            "zero-force nonlinear perturbation and stability",
            "finite-energy initial data and decay",
            "compare with the Gibbon-Fokas-Doering coupled ansatz",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(build_report(), indent=2, sort_keys=True))
