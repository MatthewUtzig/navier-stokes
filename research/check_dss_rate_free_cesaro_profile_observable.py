#!/usr/bin/env python3
"""Exact-rational checks for the rate-free Cesaro observable lemma.

This checks the scalar Lipschitz inequality and representative convergence
sequences. It is not a PDE solver or a proof of profile convergence.
"""
from fractions import Fraction as F
from math import isqrt


def power_lipschitz(a: int, K: F, x: F, y: F) -> bool:
    assert a >= 1 and 0 <= x <= K and 0 <= y <= K
    return abs(x**a - y**a) <= a * K**(a - 1) * abs(x - y)


def check_power_lipschitz_grid() -> None:
    for a in range(1, 7):
        for K in (F(1), F(2), F(5, 2)):
            for i in range(21):
                x = K * F(i, 20)
                for j in range(21):
                    y = K * F(j, 20)
                    assert power_lipschitz(a, K, x, y)


def periodic_mass(sequence, period: int) -> F:
    assert len(sequence) % period == 0
    return sum(sequence[:period], F(0))


def check_cesaro_examples() -> None:
    # A positive periodic reference with period mass 1/2.
    period = [F(1, 4), F(1, 4)]
    M = periodic_mass(period, 2)
    assert M == F(1, 2)

    # Defects 1/(n+1) tend to zero but are not summable. Their cumulative
    # contribution is unbounded while their contribution per period vanishes.
    previous_average = None
    for N in (10, 100, 1000, 10000):
        defect_sum = sum((F(1, n + 1) for n in range(2 * N)), F(0))
        total = N * M + defect_sum
        error_per_period = (total - N * M) / N
        assert defect_sum > 1
        assert error_per_period > 0
        assert error_per_period < 1
        if previous_average is not None:
            assert error_per_period < previous_average
        previous_average = error_per_period

    # The integer-floor envelope 1/floor(sqrt(n+1)) is non-summable,
    # tends to zero, and has cumulative growth comparable to sqrt(N).
    # It therefore shows that the o(N) remainder need not be o(sqrt(N)).
    previous_average = None
    for N in (25, 100, 400):
        defect_sum = sum((F(1, isqrt(n + 1)) for n in range(2 * N)), F(0))
        average = defect_sum / N
        assert defect_sum * defect_sum > N
        assert average > 0
        if previous_average is not None:
            assert average < previous_average
        previous_average = average


if __name__ == "__main__":
    check_power_lipschitz_grid()
    check_cesaro_examples()
    print("PASS: exact-rational power-observable Lipschitz grid")
    print("PASS: positive periodic mass plus vanishing non-summable defects")
