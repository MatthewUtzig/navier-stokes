#!/usr/bin/env python3
"""Exact-rational regression for anisotropic Hölder trace interpolation.

This checks exponent algebra and the radial L3 integrability threshold.
It is not a proof of the geometric maximum-to-mass lemma or a PDE result.
"""
from fractions import Fraction as F
from itertools import product


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def exponents(alpha: F, beta: F) -> tuple[F, F, F, F]:
    require(0 < alpha <= 1, "alpha must lie in (0, 1]")
    require(0 < beta <= 1, "beta must lie in (0, 1]")
    degree = F(2) + 1 / alpha + 2 / beta
    delta = F(2) / degree
    return degree, delta, 1 / (alpha * degree), 2 / (beta * degree)


def check_case(alpha: F, beta: F) -> None:
    degree, delta, h_power, l_power = exponents(alpha, beta)
    q_power = F(2) / degree

    require(delta == 2 * alpha * beta / (2 * alpha * beta + beta + 2 * alpha),
            f"closed-form delta mismatch for alpha={alpha}, beta={beta}")
    require(delta > 0, "positive Holder exponents must give delta > 0")
    require(delta <= F(2, 5), "Lipschitz exponents maximize delta at 2/5")

    # Substitute Q^2 ~ H^(-1/alpha) L^(-2/beta) A^D into the A bound.
    require(h_power - q_power / (2 * alpha) == 0,
            "H exponent does not cancel")
    require(l_power - q_power / beta == 0,
            "L exponent does not cancel")
    require(q_power * degree / 2 == 1,
            "A exponent does not reproduce A")

    # |W| ~ r^(-1-delta) gives radial |W|^3 measure r^(-1-3delta) dr.
    radial_power = 1 + 3 * delta
    require(radial_power > 1, "L3 radial tail must be integrable")
    require(radial_power - 1 == 3 * delta, "tail integral exponent mismatch")
    require(F(1, 1) / (3 * delta) > 0, "tail integral coefficient must be positive")


def main() -> None:
    grid = tuple(F(n, d) for n, d in (
        (1, 8), (1, 6), (1, 5), (1, 4), (1, 3), (1, 2), (1, 1)
    ))
    cases = 0
    for alpha, beta in product(grid, repeat=2):
        check_case(alpha, beta)
        cases += 1

    require(exponents(F(1), F(1))[0:2] == (F(5), F(2, 5)),
            "Lipschitz special case")
    require(exponents(F(1, 5), F(1))[0:2] == (F(9), F(2, 9)),
            "anisotropic (1/5, 1) special case")
    require(exponents(F(1, 2), F(1, 3))[0:2] == (F(10), F(1, 5)),
            "anisotropic (1/2, 1/3) special case")

    for alpha1, alpha2 in zip(grid, grid[1:]):
        for beta in grid:
            require(exponents(alpha1, beta)[1] < exponents(alpha2, beta)[1],
                    "delta must increase with alpha")
    for beta1, beta2 in zip(grid, grid[1:]):
        for alpha in grid:
            require(exponents(alpha, beta1)[1] < exponents(alpha, beta2)[1],
                    "delta must increase with beta")

    require(exponents(F(1, 1000), F(1))[1] < F(1, 100),
            "time-Hölder gain should degenerate as alpha -> 0")
    require(exponents(F(1), F(1, 1000))[1] < F(1, 100),
            "angular-Hölder gain should degenerate as beta -> 0")

    print(f"PASS: {cases} exact-rational exponent pairs; special cases, "
          "cancellation, monotonicity, and L3 tail integrability verified")


if __name__ == "__main__":
    main()
