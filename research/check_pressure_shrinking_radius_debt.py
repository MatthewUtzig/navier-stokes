#!/usr/bin/env python3
"""Exact rational witness: L1 enstrophy does not control a shrinking R^-3 weight."""
from fractions import Fraction as F


def budgets(n_terms):
    energy = F(0)
    weighted = F(0)
    for n in range(1, n_terms + 1):
        radius = F(1, 2**n)
        enstrophy_mass = F(1, 2**n)
        energy += enstrophy_mass
        weighted += radius**-3 * enstrophy_mass
    return energy, weighted


def main():
    previous = F(0)
    for n in range(1, 16):
        energy, weighted = budgets(n)
        assert energy < 1
        assert weighted == sum((F(4**k) for k in range(1, n + 1)), F(0))
        assert weighted > previous
        previous = weighted
    assert budgets(15)[0] == F(1) - F(1, 2**15)
    assert budgets(15)[1] == (4**16 - 4) // 3
    print("PASS: exact summable enstrophy budget with divergent R^-3 weighted debt")
    print({"terms": 15, "energy_budget": str(budgets(15)[0]),
           "weighted_debt": str(budgets(15)[1])})


if __name__ == "__main__":
    main()
