#!/usr/bin/env python3
"""Exact-rational checks for the DSS solenoidal Hardy/bathtub gap.

Checks the Hardy-Leray coefficient arithmetic, the weighted-tail dual
calculation, and the compatibility improvement. It does not prove the
external Hardy-Leray theorem, the PDE enstrophy identity, or profile bounds.
"""
from fractions import Fraction as Q

PI_UPPER = Q(22, 7)
SOLENOIDAL_HARDY = Q(25, 68)
KAPPA = Q(1225, 1579776)
OLD_GAP_COEFFICIENT = Q(49, 247808)


def solenoidal_hardy_constant():
    """Evaluate Hamamoto's C_{N,gamma} formula at N=3, gamma=0."""
    n = 3
    gamma = Q(0)
    base = (gamma + Q(n - 2, 2)) ** 2
    correction = min(
        Q(n - 1),
        Q(2) + Q(4 * (n - 1)) * (gamma - 1)
        / (Q(n - 1) + (gamma - Q(n, 2)) ** 2),
    )
    value = base + correction
    assert correction == Q(2, 17)
    assert value == SOLENOIDAL_HARDY
    return value


def radial_tail_correction(radius: Q):
    """Exact integral of (1-r^2/R^2)/(1+r)^4 over [R,infinity)."""
    first = Q(1, 3 * (radius + 1) ** 3)
    second = Q(
        3 * radius**2 + 3 * radius + 1,
        3 * radius**2 * (radius + 1) ** 3,
    )
    exact = -Q(
        2 * radius + 1,
        3 * radius**2 * (radius + 1) ** 2,
    )
    assert first - second == exact
    return exact


def tail_bathtub_floor(c_omega_sq: Q, mass: Q):
    """Rational lower bound for J=int rho/r^2 from rho<=C^2/(1+r)^4."""
    assert c_omega_sq > 0 and mass > 0
    # The envelope implies mass <= 4*pi*C^2/3 < 4*pi_upper*C^2/3.
    assert mass <= Q(4, 3) * PI_UPPER * c_omega_sq
    radius = 4 * PI_UPPER * c_omega_sq / mass
    assert radius >= 3

    # Exact radial correction:
    # int_R^inf (1-r^2/R^2)/(1+r)^4 dr
    #   = -(2R+1)/(3R^2(R+1)^2).
    exact_correction_factor = (2 * radius + 1) / (
        3 * (radius + 1) ** 2
    )
    assert exact_correction_factor <= Q(2, 3) / radius

    # Replace pi by 22/7 in the negative correction and optimize at
    # R=4*pi_upper*C^2/B.
    dual_floor = (
        mass / radius**2
        - 8 * PI_UPPER * c_omega_sq / (3 * radius**3)
    )
    expected = mass**3 / (
        48 * PI_UPPER**2 * c_omega_sq**2
    )
    assert dual_floor == expected
    return radius, expected


def enstrophy_floor(c_omega_sq: Q, mass: Q):
    radius, j_floor = tail_bathtub_floor(c_omega_sq, mass)
    a_floor = solenoidal_hardy_constant() * j_floor
    expected = KAPPA * mass**3 / c_omega_sq**2
    assert a_floor == expected
    return radius, a_floor


def compare_old_gap(c_omega_sq: Q, b_lower: Q):
    assert c_omega_sq > 0 and b_lower > 0
    # The envelope mass cap implies the old max{1,R0} branch is inactive:
    # (176/7)*C^2/b_* >= 6.
    assert b_lower <= Q(4, 3) * PI_UPPER * c_omega_sq
    old_radius = Q(176, 7) * c_omega_sq / b_lower
    assert old_radius >= 6
    old_gamma = Q(1, 8) / old_radius**2
    new_gamma = KAPPA * b_lower**2 / c_omega_sq**2
    ratio = new_gamma / old_gamma
    assert ratio == Q(200, 51)
    return old_gamma, new_gamma, ratio


def compatibility(c1: Q, c_omega_sq: Q, b_lower: Q, nu: Q):
    assert c1 > 0 and c_omega_sq > 0 and b_lower > 0 and nu > 0
    gamma = KAPPA * b_lower**2 / c_omega_sq**2
    mean_floor = Q(1, 4) + nu * gamma
    required = mean_floor * b_lower
    upper = Q(44, 105) * c1 * c_omega_sq
    return required, upper, required <= upper


def main():
    c = solenoidal_hardy_constant()
    print(f"PASS solenoidal Hardy-Leray constant C_3,0={c}")

    for radius in (Q(3), Q(7, 2), Q(11, 3), Q(100)):
        radial_tail_correction(radius)
    print("PASS exact weighted-tail radial integral")

    for c_omega_sq, mass in (
        (Q(1), Q(1, 2)),
        (Q(3, 5), Q(2, 3)),
        (Q(7, 4), Q(1, 3)),
        (Q(100), Q(1, 1000)),
    ):
        radius, a_floor = enstrophy_floor(c_omega_sq, mass)
        print(f"PASS bathtub C^2={c_omega_sq} B={mass} R={radius} A_floor={a_floor}")

    old_gamma, new_gamma, ratio = compare_old_gap(Q(1), Q(1, 2))
    assert new_gamma > old_gamma
    print(f"PASS gap improvement old={old_gamma} new={new_gamma} ratio={ratio}")

    c_omega_sq, b_lower, nu = Q(1), Q(1, 2), Q(1)
    required, upper, ok = compatibility(Q(2), c_omega_sq, b_lower, nu)
    assert ok and required < upper
    print("PASS compatible decay-constant case")

    c1_boundary = Q(105, 44) * required / c_omega_sq
    required_eq, upper_eq, ok_eq = compatibility(
        c1_boundary, c_omega_sq, b_lower, nu
    )
    assert ok_eq and required_eq == upper_eq
    print("PASS exact rational compatibility boundary")

    required_bad, upper_bad, ok_bad = compatibility(
        c1_boundary - Q(1, 1000), c_omega_sq, b_lower, nu
    )
    assert not ok_bad and required_bad > upper_bad
    print("PASS incompatible strain envelope rejected")

    _, _, ratio2 = compare_old_gap(Q(7, 4), Q(1, 3))
    assert ratio2 == Q(200, 51)
    print("PASS old/new coefficient ratio is parameter-independent")
    print("PASS exact-rational solenoidal Hardy/bathtub arithmetic")


if __name__ == "__main__":
    main()
