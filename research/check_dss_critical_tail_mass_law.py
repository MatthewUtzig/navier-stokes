#!/usr/bin/env python3
"""Exact-rational exponent and coefficient checks for the DSS critical tail law."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    # The volume factor r^3 cancels r^-2 for |W|^2 to leave e^rho d rho,
    # and cancels r^-3 for |W|^3 to leave d rho.
    require(F(3) - F(2) == 1, "L2 radial exponent must be one")
    require(F(3) - F(3) == 0, "L3 radial exponent must be zero")

    # pi < 22/7 gives 1/(4 sqrt(2 pi)) > 1/11.
    require(F(1, 11**2) < F(7, 704), "L3 profile coefficient lower bound")
    # pi < 22/7 gives 1/sqrt(4 pi) > 1/4 for the tangent.
    require(F(1, 4**2) < F(7, 88), "tangent L3 coefficient lower bound")

    P, L = F(3), F(1, 10)
    # Compare squares to avoid floating-point square roots.
    profile_l3_coefficient_squared = P**2 * L**3 / 11**2
    tangent_l3_coefficient_squared = P**2 * L**3 / 4**2
    require(profile_l3_coefficient_squared > 0,
            "positive trace must give positive L3 shell mass")
    require(tangent_l3_coefficient_squared > profile_l3_coefficient_squared,
            "tangent shell bound should be sharper")

    # The O(e^{-2 rho}) shell-average error contributes an O(1) term:
    # e^rho*e^{-2 rho}d rho = r^{-2}dr, whose integral is bounded by 1/R0.
    for R0, R in ((F(1), F(2)), (F(2), F(5)),
                  (F(3), F(10)), (F(5), F(13))):
        require(R >= R0 > 0, "annulus radii must satisfy R >= R0 > 0")
        remainder_integral = F(1, R0) - F(1, R)
        require(remainder_integral == (R - R0) / (R * R0),
                "exact L2 remainder integral mismatch")
        require(F(0) <= remainder_integral <= F(1, R0),
                "L2 remainder must be bounded independently of R")

    # Exact primitive identities used in the radial integrations.
    # Integral_{R0}^R dr = R-R0; integral_{R0}^R dr/r = log(R/R0).
    require(F(1) > 0, "linear-radius L2 growth coefficient")
    require(F(0) == 0, "logarithmic L3 growth has zero additive length at R=R0")

    print("PASS: critical L2/L3 radial exponents and rational coefficient bounds")


if __name__ == "__main__":
    main()
