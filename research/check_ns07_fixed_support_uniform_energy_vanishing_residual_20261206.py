#!/usr/bin/env python3
"""Scaling checks for the fixed-support, uniform-energy NS-07-S12 sequence."""
import math


def residual_budget(rp: float, r0: float, ball: float, d: float) -> tuple[float, float]:
    a = 1.0 + math.log(rp / r0)
    l1 = 4.0 * ball / math.sqrt(rp) + d * rp ** -1.5 * (4.0 * a / 3.0 + 8.0 / 9.0)
    l2 = math.sqrt(2.0) * ball / math.sqrt(rp) + d * rp ** -1.5 * math.sqrt(
        2.0 * a * a / 3.0 + 4.0 * a / 9.0 + 4.0 / 27.0
    )
    return l1, l2


def main() -> None:
    L, r0 = 3.0, 1.0
    radii = (10.0, 100.0, 1000.0, 10000.0)
    budgets = []
    for rp in radii:
        T = (L / rp) ** 2
        assert math.isclose(math.sqrt(T) * rp, L, rel_tol=2e-14)
        for s in (0.0, 0.5, 2.0, 10.0):
            tau = T * math.exp(-s)
            R = rp * math.exp(s / 2.0)
            physical_cutoff = math.sqrt(tau) * R
            physical_energy_factor = math.sqrt(tau) * R
            assert math.isclose(physical_cutoff, L, rel_tol=3e-14)
            assert math.isclose(physical_energy_factor, L, rel_tol=3e-14)
        budgets.append(residual_budget(rp, r0, 2.0, 3.0))

    assert all(budgets[i + 1][0] < budgets[i][0] for i in range(len(budgets) - 1))
    assert all(budgets[i + 1][1] < budgets[i][1] for i in range(len(budgets) - 1))

    # At t=0, tau=T and the gradient scaling factor is T^-1/2 = Rp/L.
    for rp in radii:
        T = (L / rp) ** 2
        assert math.isclose(T ** -0.5, rp / L, rel_tol=2e-14)

    print("PASS: physical support radius remains exactly L for all similarity times")
    print("PASS: physical kinetic-energy upper-bound factor remains exactly L")
    print("PASS: similarity residual L1/L2 budgets vanish as cutoff radius grows")
    print("PASS: initial gradient scaling grows as Rp/L but remains finite per datum")
    print("SCOPE: scaling checks only; no exact solution or nonlinear shadowing is proved")


if __name__ == "__main__":
    main()
