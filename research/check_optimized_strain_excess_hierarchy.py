#!/usr/bin/env python3
"""Exact-rational checks for the backward-DSS strain-excess hierarchy."""

from fractions import Fraction as F


def optimizer(nu_a: F, b: F) -> F:
    if nu_a <= 0 or b <= 0:
        raise ValueError("nu*A and B must be positive")
    return nu_a / b


def tangent_bound(q: int, nu_a: F, b: F, d: F) -> F:
    """Integrated convex-tangent lower bound for H_q."""
    if q < 1 or d <= 0:
        raise ValueError("require q >= 1 and d > 0")
    return q * nu_a * d ** (q - 1) - (q - 1) * b * d**q


def jensen_bound(q: int, nu_a: F, b: F) -> F:
    """The exact moment lower bound (nu*A)^q / B^(q-1)."""
    if q < 1 or nu_a <= 0 or b <= 0:
        raise ValueError("require q >= 1, nu*A > 0, and B > 0")
    return nu_a**q / b ** (q - 1)


def cap_is_consistent(delta: F, nu_a: F, b: F) -> bool:
    """A pointwise cap x_+ <= delta requires delta >= nu*A/B."""
    return delta >= optimizer(nu_a, b)


def main() -> None:
    nu_a = F(3, 2)
    b = F(2)
    d_star = optimizer(nu_a, b)
    assert d_star == F(3, 4)

    # For a feasible pointwise cap, the unconstrained optimizer is inside
    # the cap. A smaller cap contradicts the enstrophy identity.
    feasible_delta = F(4, 5)
    impossible_delta = F(2, 3)
    assert cap_is_consistent(feasible_delta, nu_a, b)
    assert not cap_is_consistent(impossible_delta, nu_a, b)

    trial_thresholds = (F(1, 4), F(1, 2), d_star, F(1), F(2))
    for q in (1, 2, 3, 4, 5):
        exact = jensen_bound(q, nu_a, b)
        assert tangent_bound(q, nu_a, b, d_star) == exact
        for d in trial_thresholds:
            assert tangent_bound(q, nu_a, b, d) <= exact

    print("PASS: backward-DSS sign convention, Jensen hierarchy, "
          "unconstrained optimizer, and cap consistency")


if __name__ == "__main__":
    main()
