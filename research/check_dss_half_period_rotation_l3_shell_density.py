#!/usr/bin/env python3
"""Exact-rational regression for the half-period rotational DSS L3 bound.

This checks algebraic constants, exponent bookkeeping, and rational sufficient
conditions only. It does not verify a Navier-Stokes profile, the pressure
estimate, the positive trace theorem, the numerical certificate, or stability.
"""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def check_case(
    period: F,
    a0: F,
    delta: F,
    sigma: F,
    lipschitz: F,
    remainder: F,
    radius: F,
    kappa: F,
    gamma: F,
) -> tuple[F, F, F]:
    require(period > 0, "period must be positive")
    require(a0 > 0 and lipschitz > 0, "patch amplitude and Lipschitz bound")
    require(F(0) < delta < period / 8, "radial patches must be disjoint")
    require(F(0) < sigma <= 1, "spherical-cap radius must lie in (0,1]")
    require(
        delta**2 + sigma**2 <= a0**2 / (4 * lipschitz**2),
        "product-metric patch must fit inside the Lipschitz witness ball",
    )
    require(remainder > 0 and radius >= 1, "remainder and radius must be positive")
    require(
        radius**2 >= (4 * remainder / a0) ** 5,
        "R0 must make r*|E| <= a0/4 for all r >= R0",
    )
    require(F(0) < kappa < F(1, 4), "Theorem 1.1 supplies one kappa in (0,1/4)")
    radius_decay_exponent = F(1, 2) - 2 * kappa
    require(radius_decay_exponent > 0, "physical concentration radius must decay")
    require(gamma > 0, "logarithmic margin must be positive")

    # For 0 < sigma <= 1, the alternating Taylor lower bound gives
    # 1-cos(sigma) >= sigma^2/2 - sigma^4/24 >= sigma^2/3.
    taylor_lower = sigma**2 / 2 - sigma**4 / 24
    require(taylor_lower >= sigma**2 / 3, "cosine-cap lower bound")

    # With pi >= 3, m0 >= a0^3 * delta * sigma^2 / 16.
    m0_lower = a0**3 * delta * sigma**2 / 16

    # Identity period S alone gives 2*m0/S; the half-period screw symmetry
    # gives 4*m0/S because radial patch centers repeat every S/4.
    old_density = 2 * m0_lower / period
    new_density = 4 * m0_lower / period
    require(new_density == 2 * old_density, "half-period symmetry must double shell density")

    # For the single kappa furnished by Theorem 1.1, the transfer coefficient
    # is 2*kappa*(4*m0/S) = 8*kappa*m0/S. Do not optimize kappa without a
    # common-data theorem valid for every kappa.
    all_time_l3_coefficient = 8 * kappa * m0_lower / period
    require(all_time_l3_coefficient > 0, "all-time critical-L3 coefficient")

    # If L >= L0 > 0, pi <= 22/7 gives ||F||_infinity^2 >= 7*L0/88.
    pi_upper = F(22, 7)
    trace_witness_factor = F(1, 1) / (4 * pi_upper)
    require(trace_witness_factor == F(7, 88), "trace-to-witness rational enclosure")
    return m0_lower, new_density, all_time_l3_coefficient


def main() -> None:
    # Illustrative rational inputs only; S=9/25 is not asserted to be the
    # exact period of the unpublished certificate.
    m0, density, transfer = check_case(
        period=F(9, 25),
        a0=F(1, 2),
        delta=F(1, 40),
        sigma=F(1, 10),
        lipschitz=F(1),
        remainder=F(1),
        radius=F(200),
        kappa=F(1, 8),
        gamma=F(1),
    )
    require(m0 == F(1, 512000), "sample patch-mass coefficient")
    require(density == F(1, 46080), "sample half-period shell density")
    require(transfer == F(1, 184320), "sample fixed-kappa L3 transfer")
    print("PASS: rational spherical-cap and patch-radius bounds")
    print("PASS: explicit remainder threshold")
    print("PASS: half-period rotation doubles shell density")
    print("PASS: fixed-kappa all-time L3 transfer coefficient")
    print("PASS: physical concentration radius exponent is positive")
    print("PASS: logarithmic margin is positive")
    print("NOTE: algebraic regression only; no PDE or certificate verification")


if __name__ == "__main__":
    main()
