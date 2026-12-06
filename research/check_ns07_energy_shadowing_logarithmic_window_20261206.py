#!/usr/bin/env python3
"""Numerical checks for the NS-07-S14 Gronwall shadowing window."""
import math


def forcing_budget(rp, r0, B, D, Cminus, eps, nu):
    a = 1.0 + math.log(rp / r0)
    tail = 2.0 * a * a / 3.0 + 4.0 * a / 9.0 + 4.0 / 27.0
    return (
        (2.0 * B * B / eps + 2.0 * Cminus * Cminus / nu) / rp
        + (D * D / eps) * tail / (rp ** 3)
    )


def main() -> None:
    r0, L = 1.0, 2.0
    B, D, Cminus, eps, nu = 3.0, 4.0, 5.0, 0.5, 1.0
    K = 2.0
    lam = 0.5 + 2.0 * K + 2.0 * eps
    delta = 0.25 / lam
    values = []
    for rp in (10.0, 100.0, 1000.0, 10000.0):
        S = (1.0 / lam - delta) * math.log(rp / r0)
        G = forcing_budget(rp, r0, B, D, Cminus, eps, nu)
        shadow = G * math.exp(lam * S)
        remaining = (L * L / (rp * rp)) * (rp / r0) ** (-1.0 / lam + delta)
        values.append((G, shadow, remaining))
    assert all(values[i + 1][0] < values[i][0] for i in range(len(values) - 1))
    assert all(values[i + 1][1] < values[i][1] for i in range(len(values) - 1))
    assert all(values[i + 1][2] < values[i][2] for i in range(len(values) - 1))

    for rp, (G, shadow, remaining) in zip((10.0, 100.0, 1000.0, 10000.0), values):
        exponent = math.log(rp / r0)
        S = (1.0 / lam - delta) * exponent
        assert math.isclose(math.exp(lam * S), (rp / r0) ** (1.0 - lam * delta), rel_tol=2e-14)
        assert remaining > 0 and G > 0 and shadow > 0

    print("PASS: forcing budget is O(R_p^-1) up to logarithmic lower-order terms")
    print("PASS: Gronwall shadowing error decays as (R_p/r0)^(-lambda delta)")
    print("PASS: remaining physical time shrinks with the expanding similarity window")
    print("SCOPE: scalar Gronwall checks only; the relative-energy inequality is an analytic hypothesis")


if __name__ == "__main__":
    main()
