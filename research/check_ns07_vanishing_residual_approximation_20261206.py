#!/usr/bin/env python3
"""Numerical sanity checks for the NS-07-S10 cutoff approximation scalings."""
import math


def residual_budget(rp: float, r0: float, ball: float, d: float) -> tuple[float, float]:
    a = 1.0 + math.log(rp / r0)
    l1 = 4.0 * ball / math.sqrt(rp) + d * rp ** -1.5 * (4.0 * a / 3.0 + 8.0 / 9.0)
    l2 = math.sqrt(2.0) * ball / math.sqrt(rp) + d * rp ** -1.5 * math.sqrt(
        2.0 * a * a / 3.0 + 4.0 * a / 9.0 + 4.0 / 27.0
    )
    return l1, l2


def main() -> None:
    r0, ball, d = 1.0, 2.0, 3.0
    budgets = [residual_budget(rp, r0, ball, d) for rp in (10.0, 100.0, 1000.0, 10000.0)]
    assert all(budgets[i + 1][0] < budgets[i][0] for i in range(len(budgets) - 1))
    assert all(budgets[i + 1][1] < budgets[i][1] for i in range(len(budgets) - 1))

    # The physical energy prefactor cancels the expanding similarity support:
    # tau^(1/2) * R(s) = exp(-s/2) * Rp * exp(s/2) = Rp.
    for rp in (1.0, 10.0, 1000.0):
        for s in (0.0, 0.5, 1.0, 5.0, 20.0):
            tau_half = math.exp(-s / 2.0)
            radius = rp * math.exp(s / 2.0)
            assert math.isclose(tau_half * radius, rp, rel_tol=2e-14, abs_tol=0.0)

    # On a compact K inside B_M, Rp>M is sufficient for exact agreement
    # throughout s>=0 because R(s)>=Rp.
    for m, rp in ((1.0, 2.0), (10.0, 11.0), (100.0, 101.0)):
        assert rp > m
        for s in (0.0, 1.0, 10.0):
            assert rp * math.exp(s / 2.0) > m

    print("PASS: L1 and L2 residual budgets decay along increasing cutoff radii")
    print("PASS: physical-energy scaling cancels the expanding similarity radius")
    print("PASS: exact local agreement holds on fixed compact sets for large cutoff")
    print("SCOPE: scaling sanity only; no compactness or exact-solution passage is proved")


if __name__ == "__main__":
    main()
