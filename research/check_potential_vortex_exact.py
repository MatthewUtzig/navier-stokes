#!/usr/bin/env python3
"""Dependency-free exact-rational checks for the potential-vortex identities.

This is an independent regression checker, not a symbolic proof: it evaluates
closed-form derivative identities at several exact rational points using
fractions.Fraction.  The accompanying derivations in
POTENTIAL_VORTEX_OUTER_MODEL.md remain the mathematical argument.
"""
from fractions import Fraction as Q
import json


def lap_potential(r, c):
    # f=c/r; f'' + f'/r - f/r^2
    return 2*c/r**3 - c/r**3 - c/r**3


def pressure_balance_potential(r, c):
    # (u.grad)u_r + p_r = -f^2/r + d[-c^2/(2r^2)]/dr
    return -(c/r)**2/r + c**2/r**3


def lap_core(r, a, c):
    # f=c*r/(r^2+a^2), with its first and second derivatives.
    d = r*r + a*a
    fp = c*(a*a-r*r)/d**2
    fpp = 2*c*r*(r*r-3*a*a)/d**3
    f = c*r/d
    return fpp + fp/r - f/r**2


def lap_core_expected(r, a, c):
    d = r*r + a*a
    return -8*c*a*a*r/d**3


def pressure_balance_core(r, a, c):
    d = r*r + a*a
    f = c*r/d
    # p=-c^2/(2d), so p_r=c^2*r/d^2.
    return -f*f/r + c*c*r/d**2


def omega_core_from_circulation_derivative(r, a, c):
    # Differentiate r*f = c*r^2/(r^2+a^2), then divide by r.
    d = r*r + a*a
    d_r_rf = c*(2*r*d - 2*r**3)/d**2
    return d_r_rf/r


def omega_core_expected(r, a, c):
    return 2*c*a*a/(r*r+a*a)**2


def core_time_derivative_from_quotient(r, a, c, adot):
    # Quotient rule applied to c*r/(r^2+a^2), differentiating in a.
    d = r*r + a*a
    numerator = (0*d - (c*r)*(2*a))
    return numerator*adot/d**2


def verify():
    samples = [
        (Q(1, 2), Q(2, 3), Q(5, 4)),
        (Q(2), Q(3, 5), Q(-7, 3)),
        (Q(7, 4), Q(5, 2), Q(11, 7)),
        (Q(3, 7), Q(4, 9), Q(2, 5)),
    ]
    checks = {
        "potential_laplacian_zero": all(lap_potential(r, c) == 0 for r, a, c in samples),
        "potential_pressure_balance": all(pressure_balance_potential(r, c) == 0 for r, a, c in samples),
        "core_laplacian_formula": all(lap_core(r, a, c) == lap_core_expected(r, a, c) for r, a, c in samples),
        "core_pressure_balance": all(pressure_balance_core(r, a, c) == 0 for r, a, c in samples),
        "core_vorticity_formula": all(omega_core_from_circulation_derivative(r, a, c) == omega_core_expected(r, a, c) for r, a, c in samples),
        "core_time_derivative_scaling": all(
            core_time_derivative_from_quotient(r, a, c, Q(3, 8))
            == -2*c*a*r*Q(3, 8)/(r*r+a*a)**2 for r, a, c in samples
        ),
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    # Exact radial circulation integral:
    # 2*pi*int_0^inf r*omega_z dr
    # =4*pi*c*a^2*int_0^inf r/(r^2+a^2)^2 dr =2*pi*c.
    return {
        "schema": "navier_stokes.potential_vortex.rational_regression.v1",
        "arithmetic": "fractions.Fraction (exact rational)",
        "sample_count": len(samples),
        "checks": checks,
        "analytic_circulation_identity": "2*pi*c",
        "potential_vortex_energy_per_axial_length_epsilon_to_R": "2*pi*c^2*log(R/epsilon)",
        "smooth_core_energy_per_axial_length_zero_to_R": "pi*c^2*(log((R^2+a^2)/a^2)+a^2/(R^2+a^2)-1)",
        "scope": "pointwise rational regression plus separately stated analytic integral",
        "limitations": [
            "finite samples do not replace a symbolic derivation",
            "the cylindrical potential vortex is singular on the axis",
            "the z-independent model has infinite three-dimensional kinetic energy",
            "no unforced finite-energy blowup construction is established",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True, indent=2))
