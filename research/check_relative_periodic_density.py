#!/usr/bin/env python3
"""Regression checks for the positive-density estimate of DSS blow-up times.

This checks only the geometric-series and logarithmic-density calculations.
It does not construct or solve Navier-Stokes.
"""
from __future__ import annotations

from math import ceil, exp, floor, isclose, sinh


def lower_bound_fraction(period: float, delta: float) -> float:
    if not (period > 0.0 and 0.0 < delta < period / 2.0):
        raise ValueError("require period > 0 and 0 < delta < period/2")
    return exp(-period) * (1.0 - exp(-2.0 * delta)) / (1.0 - exp(-period))


def exact_fraction(period: float, delta: float, phase: float,
                   s_epsilon: float, terminal_time: float = 2.7) -> float:
    """Fraction contributed by all complete windows inside (T-epsilon,T)."""
    n0 = ceil((s_epsilon + delta - phase) / period)
    first_center = phase + n0 * period
    epsilon = terminal_time * exp(-s_epsilon)
    total_measure = (
        2.0 * terminal_time * sinh(delta) * exp(-first_center)
        / (1.0 - exp(-period))
    )
    return total_measure / epsilon


def log_window_density(period: float, delta: float,
                       phase: float, left: float, length: float) -> float:
    right = left + length
    n_min = floor((left - phase - delta) / period) - 1
    n_max = ceil((right - phase + delta) / period) + 1
    occupied = 0.0
    for n in range(n_min, n_max + 1):
        center = phase + n * period
        occupied += max(
            0.0,
            min(right, center + delta) - max(left, center - delta),
        )
    return occupied / length


def check_interval_length_formula() -> None:
    terminal_time = 2.7
    for period in (0.19, 0.7, 1.6):
        for delta in (0.05 * period, 0.2 * period, 0.49 * period):
            for center in (0.3 * period, 4.2 * period, 17.8 * period):
                left = terminal_time * (1.0 - exp(-(center - delta)))
                right = terminal_time * (1.0 - exp(-(center + delta)))
                observed = right - left
                expected = 2.0 * terminal_time * exp(-center) * sinh(delta)
                assert isclose(observed, expected, rel_tol=2e-12, abs_tol=2e-12)


def check_physical_density_lower_bound() -> None:
    for period in (0.19, 0.7, 1.6):
        for delta in (0.05 * period, 0.2 * period, 0.49 * period):
            bound = lower_bound_fraction(period, delta)
            assert 0.0 < bound < 1.0
            for phase_fraction in (0.0, 0.13, 0.71, 0.99):
                phase = phase_fraction * period
                for offset in (4.1, 10.37, 100.2):
                    s_epsilon = offset * period
                    observed = exact_fraction(period, delta, phase, s_epsilon)
                    assert observed + 2e-12 >= bound, (
                        period, delta, phase, s_epsilon, observed, bound
                    )


def check_logarithmic_density() -> None:
    for period in (0.19, 0.7, 1.6):
        for delta in (0.05 * period, 0.2 * period, 0.49 * period):
            target = 2.0 * delta / period
            for phase_fraction in (0.0, 0.37, 0.83):
                phase = phase_fraction * period
                left = 137.2 * period + 0.17 * period
                observed = log_window_density(
                    period, delta, phase, left, 4000.0 * period
                )
                assert abs(observed - target) < 2e-4, (
                    period, delta, phase, observed, target
                )


def main() -> None:
    check_interval_length_formula()
    check_physical_density_lower_bound()
    check_logarithmic_density()
    print("PASS: interval lengths, positive physical-time fraction, and log density")


if __name__ == "__main__":
    main()
