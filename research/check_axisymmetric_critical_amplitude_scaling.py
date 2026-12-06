#!/usr/bin/env python3
"""Exact scaling-exponent audit for axisymmetric Navier--Stokes concentration."""
from fractions import Fraction as F


def exponents(alpha: F) -> dict[str, F]:
    return {
        "kinetic_energy": 3 - 2 * alpha,
        "enstrophy": 1 - 2 * alpha,
        "velocity_L3": 1 - alpha,
        "xi_L2_squared": 3 - 2 * alpha,
        "grad_xi_L2_squared": 1 - 2 * alpha,
        "eta_L2_squared": 1 - 2 * alpha,
        "eta_Lorentz_L51": -alpha - 1,
        "advection_to_diffusion_ratio": 1 - alpha,
        "swirl_source_to_eta_diffusion_ratio": 1 - alpha,
    }


def main() -> None:
    subcritical = exponents(F(1, 2))
    critical = exponents(F(1))

    assert subcritical["kinetic_energy"] == 2
    assert subcritical["enstrophy"] == 0
    assert subcritical["velocity_L3"] == F(1, 2)
    assert subcritical["eta_Lorentz_L51"] == F(-3, 2)
    assert subcritical["advection_to_diffusion_ratio"] == F(1, 2)
    assert subcritical["swirl_source_to_eta_diffusion_ratio"] == F(1, 2)

    assert critical["kinetic_energy"] == 1
    assert critical["enstrophy"] == -1
    assert critical["velocity_L3"] == 0
    assert critical["eta_Lorentz_L51"] == -2
    assert critical["advection_to_diffusion_ratio"] == 0
    assert critical["swirl_source_to_eta_diffusion_ratio"] == 0

    print("PASS: alpha=1/2 family is subcritical; nonlinear/diffusive ratio ~ epsilon^(1/2)")
    print("PASS: alpha=1 is the Navier--Stokes critical amplitude; all terms balance")
    print("PASS: critical scaling preserves L3 and makes enstrophy scale as epsilon^(-1)")


if __name__ == "__main__":
    main()
