#!/usr/bin/env python3
"""Exact-rational cutoff-flux bounds for the backward-DSS enstrophy identity."""
from __future__ import annotations

import argparse
from fractions import Fraction


def _exact_nonnegative(value: int | str | Fraction, label: str) -> Fraction:
    if isinstance(value, (bool, float)):
        raise ValueError(f"{label} must be an exact rational, not float/bool")
    result = Fraction(value)
    if result < 0:
        raise ValueError(f"{label} must be nonnegative")
    return result


def cutoff_flux_bounds(
    *,
    Cw: int | str | Fraction,
    COmega: int | str | Fraction,
    CgradOmega: int | str | Fraction,
    nu: int | str | Fraction,
    chi_slope: int | str | Fraction,
    R: int | str | Fraction,
) -> dict[str, Fraction]:
    """Bound cutoff errors assuming |W|<=Cw/r, |Omega|<=COmega/r^2,
    |grad Omega|<=CgradOmega/r^3 on the shell R<=|y|<=2R.

    The cutoff satisfies |grad chi_R|<=chi_slope/R and
    |y.grad chi_R|<=2*chi_slope. We use the rational bounds
    4*pi < 13 and 3*pi/2 < 39/8.
    """
    cw = _exact_nonnegative(Cw, "Cw")
    co = _exact_nonnegative(COmega, "COmega")
    cg = _exact_nonnegative(CgradOmega, "CgradOmega")
    viscosity = _exact_nonnegative(nu, "nu")
    slope = _exact_nonnegative(chi_slope, "chi_slope")
    radius = Fraction(R) if not isinstance(R, (bool, float)) else None
    if radius is None or radius <= 0:
        raise ValueError("R must be an exact positive rational")
    if viscosity <= 0:
        raise ValueError("nu must be positive")
    if slope <= 0:
        raise ValueError("chi_slope must be positive")

    dilation = Fraction(13) * slope * co * co / radius
    advection = Fraction(39, 8) * slope * cw * co * co / radius**3
    diffusion = Fraction(39, 8) * slope * viscosity * co * cg / radius**3
    return {
        "dilation": dilation,
        "advection": advection,
        "diffusion": diffusion,
        "total": dilation + advection + diffusion,
    }


def boundary_flux_bounds(
    *,
    Cw: int | str | Fraction,
    COmega: int | str | Fraction,
    CgradOmega: int | str | Fraction,
    nu: int | str | Fraction,
    R: int | str | Fraction,
) -> dict[str, Fraction]:
    """Bound the spherical boundary fluxes at radius R."""
    cw = _exact_nonnegative(Cw, "Cw")
    co = _exact_nonnegative(COmega, "COmega")
    cg = _exact_nonnegative(CgradOmega, "CgradOmega")
    viscosity = _exact_nonnegative(nu, "nu")
    radius = Fraction(R) if not isinstance(R, (bool, float)) else None
    if radius is None or radius <= 0:
        raise ValueError("R must be an exact positive rational")
    if viscosity <= 0:
        raise ValueError("nu must be positive")
    dilation = Fraction(13) * co * co / radius
    advection = Fraction(13) * cw * co * co / radius**3
    diffusion = Fraction(13) * viscosity * co * cg / radius**3
    return {
        "dilation": dilation,
        "advection": advection,
        "diffusion": diffusion,
        "total": dilation + advection + diffusion,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute exact cutoff and boundary-flux bounds for DSS enstrophy."
    )
    parser.add_argument("--Cw", default="1", help="velocity envelope constant")
    parser.add_argument("--COmega", default="2", help="vorticity envelope constant")
    parser.add_argument("--Cgrad", default="3", help="vorticity-gradient envelope constant")
    parser.add_argument("--nu", default="1", help="positive viscosity")
    parser.add_argument("--chi-slope", default="2", help="cutoff derivative constant")
    parser.add_argument("--R", default="10", help="shell radius")
    args = parser.parse_args()
    cutoff = cutoff_flux_bounds(
        Cw=args.Cw, COmega=args.COmega, CgradOmega=args.Cgrad,
        nu=args.nu, chi_slope=args.chi_slope, R=args.R,
    )
    boundary = boundary_flux_bounds(
        Cw=args.Cw, COmega=args.COmega, CgradOmega=args.Cgrad,
        nu=args.nu, R=args.R,
    )
    print("cutoff-error upper bounds:")
    for name, value in cutoff.items():
        print(f"  {name}: {value}")
    print("spherical-boundary-flux upper bounds:")
    for name, value in boundary.items():
        print(f"  {name}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
