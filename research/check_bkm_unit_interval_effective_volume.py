#!/usr/bin/env python3
"""Exact-rational checks for the BKM effective-volume geometric stage model."""
from fractions import Fraction as F


def inverse_volume_stage_ratio(delta: F, mu: F) -> F:
    if delta <= 0 or mu <= 0:
        raise ValueError("stage ratios must be positive")
    return delta / mu


def main() -> None:
    q = F(376, 361)
    delta = F(49, 50)
    mu = F(9, 10)

    bkm_ratio = q * delta
    dissipation_ratio = q * q * mu * delta
    inverse_volume_ratio = inverse_volume_stage_ratio(delta, mu)
    critical_mu = F(1) / (q * q * delta)

    assert bkm_ratio > 1
    assert dissipation_ratio < 1
    assert mu < critical_mu <= delta
    assert inverse_volume_ratio > 1
    assert bkm_ratio * bkm_ratio / dissipation_ratio == inverse_volume_ratio

    # Fixed-volume and duration-matched cores cannot satisfy finite dissipation.
    assert q * q * delta > 1 / delta
    assert q * q * delta * delta == bkm_ratio * bkm_ratio >= 1

    # Exact unit-BKM interval Cauchy factor: K >= B^2/D.
    for B, D in ((F(1), F(1, 4)), (F(1), F(1, 8)), (F(3, 2), F(1, 16))):
        K_lower = B * B / D
        assert K_lower * D == B * B
        assert K_lower > 0

    # If D_n is summable, the unit-BKM interval lower bound 1/D_n diverges.
    D_values = [F(1, 2**n) for n in range(1, 9)]
    inverse_sum = sum((F(1) / D for D in D_values), F(0))
    assert inverse_sum == F(510)
    assert inverse_sum >= F(len(D_values) ** 2, 1) / sum(D_values, F(0))

    print("PASS: BKM-divergence and finite-dissipation stage ratios")
    print("PASS: inverse-effective-volume stage lower-bound ratio delta/mu")
    print("PASS: unit-BKM interval Cauchy inequality and quadratic accumulation")
    print("SCOPE: exact stage algebra only; no Navier-Stokes trajectory is certified")


if __name__ == "__main__":
    main()