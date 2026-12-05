#!/usr/bin/env python3
"""Exact-rational checks for the radial profile far-field expansion."""

from __future__ import annotations

from fractions import Fraction as Q


def far_field_exponents(lam: Q, s: Q, h: Q) -> tuple[Q, Q]:
    if lam <= 0 or s <= 0 or h <= 0:
        raise ValueError("lambda, s and h must be positive")
    p = Q(2) + Q(5) / (lam * h)
    b = Q(2) * p * (p - 1) * (lam * h - 1) / (3 * s * lam)
    return p, b


def leading_balance(lam: Q, h: Q, p: Q) -> Q:
    return (12 * lam - 6 * lam * p) / h + Q(30) / (h * h)


def next_balance(lam: Q, s: Q, h: Q, p: Q, b: Q) -> Q:
    k0 = -Q(3) / h
    k1 = -Q(3) * b / h + 2 * p * (p - 1) / s
    return (
        2 * lam * (p - 1) * k1
        + 4 * p * (p - 1) * k0 / s
        + 6 * (5 * b / (h * h) - 2 * p * (p - 1) / (s * h))
    )


def verify() -> dict:
    checks: dict[str, bool] = {}
    samples = [
        (Q(1), Q(4), Q(4)),
        (Q(1, 2), Q(3), Q(5)),
        (Q(2), Q(7), Q(2)),
        (Q(3, 2), Q(2), Q(9)),
        (Q(1, 4), Q(8), Q(3)),
    ]
    exponents = []
    for lam, s, h in samples:
        p, b = far_field_exponents(lam, s, h)
        exponents.append((str(lam), str(s), str(h), str(p), str(b)))
        checks[f"leading_balance_{lam}_{s}_{h}"] = leading_balance(lam, h, p) == 0
        checks[f"next_balance_{lam}_{s}_{h}"] = next_balance(lam, s, h, p, b) == 0
        checks[f"finite_energy_decay_{lam}_{s}_{h}"] = p > 2
        checks[f"nonlinear_is_lower_order_{lam}_{s}_{h}"] = 2 * p > p + 1

    if not all(checks.values()):
        raise AssertionError(checks)

    return {
        "schema": "navier_stokes.radial_profile_algebraic_tail.v1",
        "checks": checks,
        "samples_lambda_s_h_p_b": exponents,
        "asymptotic": (
            "F(X) ~ C*X^(-p)*(1+b/X+O(X^-2)); "
            "p=2+5/(lambda*h); "
            "b=2*p*(p-1)*(lambda*h-1)/(3*s*lambda)"
        ),
        "scope": "formal far-field dominant-balance expansion of the necessary symmetry-plane ODE",
        "not_verified": [
            "existence of a global profile matching the axis Taylor series",
            "remainder estimates for the asymptotic expansion",
            "full two-dimensional similarity equation",
            "pressure compatibility",
            "Navier-Stokes blow-up",
        ],
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), indent=2, sort_keys=True))
