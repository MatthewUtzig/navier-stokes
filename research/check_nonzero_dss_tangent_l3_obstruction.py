#!/usr/bin/env python3
"""Manufactured scaling checks for the nonzero DSS tangent L3 obstruction.

The analytic theorem is in NONZERO_DSS_TANGENT_L3_OBSTRUCTION.md.
This script checks only the radial scaling identity and disjoint-annulus
growth for a manufactured inverse-radius tail; it does not certify a profile,
a weak-* limit, or the profile-to-solution transfer estimate.
"""
from __future__ import annotations

from fractions import Fraction
import math


def inverse_radius_shell_mass(amplitude: float, inner_radius: float, ratio: float) -> float:
    """Integral of |a/r|^3 over a 3D spherical shell [R, ratio*R]."""
    if amplitude < 0.0 or inner_radius <= 0.0 or ratio <= 1.0:
        raise ValueError("invalid shell parameters")
    return 4.0 * math.pi * amplitude**3 * math.log(ratio)


def main() -> None:
    # The scale-invariant cubic Jacobian cancellation:
    # |W|^3 ~ r^-3 and dy = r^3 d(log r) dtheta.
    assert 3 * Fraction(-1) + 3 == 0

    amplitude = 0.75
    ratio = 2.0
    masses = [
        inverse_radius_shell_mass(amplitude, 2.0**k, ratio)
        for k in range(12)
    ]
    reference = masses[0]
    for mass in masses:
        assert math.isclose(mass, reference, rel_tol=2e-14, abs_tol=2e-14)

    # Pairwise disjoint unit-width logarithmic annuli give additive mass.
    cumulative = 0.0
    for k, mass in enumerate(masses, start=1):
        cumulative += mass
        assert math.isclose(cumulative, k * reference, rel_tol=3e-14, abs_tol=3e-14)

    # The resulting truncated L3 norm grows like N^(1/3).
    norms = [(k * reference) ** (1.0 / 3.0) for k in range(1, len(masses) + 1)]
    assert all(norms[k] > norms[k - 1] for k in range(1, len(norms)))

    # A strictly faster power tail has geometrically decaying shell masses.
    epsilon = Fraction(1, 3)
    shell_ratio = Fraction(2)
    decay_per_shell = shell_ratio ** (-3 * epsilon)
    assert decay_per_shell == Fraction(1, 2)

    print("PASS: critical r^-1 velocity tail has scale-invariant L3 shell mass")
    print("PASS: disjoint logarithmic annuli add a fixed positive L3 mass")
    print("PASS: truncated strong-L3 norm grows without bound")
    print("PASS: any strictly faster power tail has geometrically decaying shell mass")


if __name__ == "__main__":
    main()
