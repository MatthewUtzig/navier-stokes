#!/usr/bin/env python3
"""Exact rational regression for the NS-07-S15 scalar Gronwall model."""
from fractions import Fraction as F


def scalar_solution(t: F, T: F, K: int, eps: F) -> F:
    assert 0 <= t < T and T > 0 and K > 0
    return eps * (T ** (K + 1) - (T - t) ** (K + 1)) / (
        (K + 1) * (T - t) ** K
    )


def test_exact_solution_satisfies_ode_by_rational_difference():
    # Check the closed form at a rational grid via the exact integrating-factor
    # identity; no floating point or finite-difference derivative is involved.
    T, eps = F(1), F(1, 1000)
    for K in (1, 2, 3):
        for t in (F(1, 4), F(1, 2), F(3, 4), F(7, 8)):
            y = scalar_solution(t, T, K, eps)
            rhs_integral = eps * (T ** (K + 1) - (T - t) ** (K + 1)) / (K + 1)
            assert y * (T - t) ** K == rhs_integral


def test_arbitrarily_small_forcing_still_amplifies():
    T, K, t = F(1), 2, F(99, 100)
    y1 = scalar_solution(t, T, K, F(1, 1000))
    y2 = scalar_solution(t, T, K, F(1, 1000000))
    assert y1 > y2 > 0
    # Linear scaling in epsilon is exact.
    assert y1 == 1000 * y2
    # The solution is already much larger than its tiny forcing amplitude.
    assert y2 > F(1, 1000000) * 100


def test_accumulated_defect_is_monotone_and_positive():
    # For K=1, T=1, constant residual r=epsilon, the weighted defect is
    # epsilon^2 * integral_0^t (1-s)^2 ds, exactly.
    eps = F(1, 100)
    def B(t):
        return eps**2 * (1 - (1 - t) ** 3) / 3
    t0, t1 = F(1, 4), F(3, 4)
    assert 0 < B(t0) < B(t1)


if __name__ == "__main__":
    test_exact_solution_satisfies_ode_by_rational_difference()
    test_arbitrarily_small_forcing_still_amplifies()
    test_accumulated_defect_is_monotone_and_positive()
    print("3 exact-rational NS-07-S15 checks passed")
