#!/usr/bin/env python3
"""Regression checks for phase-averaged DSS heat-closure constants.

The analytic phase-selection and weighted-Hölder proofs are in
DSS_PHASE_AVERAGED_HEAT_CLOSURE_20261205.md. This script only checks
their algebra and representative smooth periodic examples numerically.
"""
from __future__ import annotations

from math import cos, exp, expm1, fsum, pi, sin, sqrt


def periodic_mean(values: list[float]) -> float:
    return fsum(values) / len(values)


def interval_trapezoid(values: list[float], length: float) -> float:
    assert len(values) >= 2
    h = length / (len(values) - 1)
    return h * (0.5 * values[0] + fsum(values[1:-1]) + 0.5 * values[-1])


def check_period(period: float, n: int = 512) -> None:
    # Smooth, strictly positive periodic test functions.
    def g(s: float) -> float:
        return 1.2 + 0.25 * cos(2.0 * pi * s / period) + 0.1 * sin(
            4.0 * pi * s / period
        )

    def y(s: float) -> float:
        return 1.3 + 0.2 * cos(2.0 * pi * s / period - 0.2) + 0.1 * sin(
            6.0 * pi * s / period
        )

    grid = [period * j / n for j in range(n)]
    tau_grid = [period * j / n for j in range(n + 1)]
    g4_integral = period * periodic_mean([g(s) ** 4 for s in grid])
    y2_integral = period * periodic_mean([y(s) ** 2 for s in grid])
    g4_norm = g4_integral ** 0.25
    y_l1_mean = periodic_mean([y(s) for s in grid])
    y_l2_mean_bound = sqrt(y2_integral / period)

    # A(a) = int_0^P exp(2 tau) g(a+tau)^4 d tau.
    a_values: list[float] = []
    a_quarters: list[float] = []
    for a in grid:
        integrand = [exp(2.0 * tau) * g(a + tau) ** 4 for tau in tau_grid]
        integral = interval_trapezoid(integrand, period)
        a_values.append(integral)
        a_quarters.append(integral ** 0.25)

    mean_a = periodic_mean(a_values)
    mean_a_quarter = periodic_mean(a_quarters)
    predicted_mean_a = expm1(2.0 * period) / (2.0 * period) * g4_integral
    predicted_mean_a_quarter = (
        expm1(2.0 * period) / (2.0 * period)
    ) ** 0.25 * g4_norm

    # Riemann-sum error is bounded generously; the identity itself is exact.
    assert abs(mean_a - predicted_mean_a) <= 2e-5 * max(1.0, predicted_mean_a)
    assert mean_a_quarter <= predicted_mean_a_quarter * (1.0 + 2e-5)
    assert y_l1_mean <= y_l2_mean_bound * (1.0 + 1e-12)

    # A common phase must control the sum, not two independently selected phases.
    alpha, beta = 0.7, 1.3
    j_values = [alpha * y(a) + beta * a_quarters[i] for i, a in enumerate(grid)]
    common_phase_bound = (
        alpha * y_l2_mean_bound
        + beta * predicted_mean_a_quarter
    )
    assert min(j_values) <= common_phase_bound * (1.0 + 2e-5)

    # The new phase-average and weighted-Hölder factors improve the old ones.
    old_phase = exp(period / 2.0)
    new_phase = (expm1(2.0 * period) / (2.0 * period)) ** 0.25
    assert new_phase < old_phase

    length = -expm1(-period)
    old_holder = length ** (1.0 / 12.0)
    new_holder = (-expm1(-6.0 * period) / 6.0) ** (1.0 / 12.0)
    assert new_holder < old_holder


def main() -> None:
    for period in (0.05, 0.2, 1.0, 3.0):
        check_period(period)
    print("phase-averaged heat/DSS closure checks: PASS")


if __name__ == "__main__":
    main()
