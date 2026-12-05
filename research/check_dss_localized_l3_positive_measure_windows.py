#!/usr/bin/env python3
"""Exact-rational checks for optimized DSS positive-measure log-time windows."""
from fractions import Fraction as Q
from math import ceil


def phase_measure_lower_bound(mean_floor: Q, phase_cap: Q, threshold: Q) -> Q:
    if (
        mean_floor <= 0
        or phase_cap < mean_floor
        or threshold < 0
        or threshold >= mean_floor
    ):
        raise ValueError("require 0 <= threshold < mean_floor <= phase_cap")
    return (mean_floor - threshold) / (phase_cap - threshold)


def phase_shift(phase: Q, n: int, kappa: Q, period: Q) -> tuple[int, Q]:
    if not (0 <= phase < period) or n <= 0 or not (0 < kappa < Q(1, 4)):
        raise ValueError("invalid phase, scale, or stability exponent")
    target = Q(n, 1) / (2 * kappa)
    shift = ceil((target - phase) / period)
    shifted = phase + shift * period
    assert target <= shifted < target + period
    return shift, shifted


def check_measure_extremizers() -> int:
    tested = 0
    means = (Q(1, 100), Q(1, 8), Q(1, 4), Q(1, 2), Q(1))
    caps = (Q(1), Q(3, 2), Q(2), Q(4), Q(10), Q(100))
    for cap in caps:
        for mean in means:
            if mean > cap:
                continue
            for threshold in (Q(0), mean / 4, mean / 2, 3 * mean / 4):
                delta = phase_measure_lower_bound(mean, cap, threshold)
                extremal_mean = (1 - delta) * threshold + delta * cap
                assert extremal_mean == mean
                assert 0 < delta <= 1
                for larger in (delta, (1 + delta) / 2, Q(1)):
                    assert (1 - larger) * threshold + larger * cap >= mean
                tested += 1
    return tested


def check_constant_error_absorption() -> int:
    tested = 0
    cases = (
        (Q(1, 8), Q(2), Q(1, 2)),
        (Q(1, 4), Q(5), Q(1, 3)),
        (Q(1, 2), Q(10), Q(1, 4)),
    )
    for alpha, error_constant, d in cases:
        epsilon = 1 - (1 - d) ** 3
        assert 0 < epsilon < 1
        n_min = ceil(error_constant**3 / (d**3 * alpha))
        for n in (n_min, n_min + 1, n_min + 10):
            assert error_constant**3 <= d**3 * alpha * n
            tested += 1
    return tested


def check_phase_shift_windows() -> int:
    tested = 0
    periods = (Q(1, 2), Q(1), Q(3, 2), Q(3), Q(7))
    kappas = (Q(1, 16), Q(1, 8), Q(3, 16), Q(1, 5), Q(1, 4) - Q(1, 100))
    for period in periods:
        for kappa in kappas:
            n0 = int(2 * kappa * period) + 2
            phases = (Q(0), period / 5, 2 * period / 5, 4 * period / 5)
            for n in range(n0, n0 + 5):
                images = []
                for phase in phases:
                    shift, shifted = phase_shift(phase, n, kappa, period)
                    assert shift >= 0
                    assert Q(n, 1) - shifted / 2 <= -(Q(1, 2) - 2 * kappa) * shifted
                    images.append(shifted)
                    tested += 1
                assert len(images) == len(set(images))

            spacing = int(2 * kappa * period) + 1
            assert Q(spacing, 1) / (2 * kappa) > period
            starts = [Q(n0 + j * spacing, 1) / (2 * kappa) for j in range(6)]
            for left, right in zip(starts, starts[1:]):
                assert right >= left + period
                tested += 1
    return tested


def check_coefficient_density_frontier() -> int:
    tested = 0
    cases = (
        (Q(1, 4), Q(1), Q(1, 8), Q(1, 100)),
        (Q(1, 2), Q(2), Q(6, 25), Q(9, 100)),
        (Q(1, 8), Q(1, 2), Q(1, 16), Q(1, 200)),
    )
    for b3, cap, kappa, gamma in cases:
        threshold = gamma / (2 * kappa)
        assert 0 < threshold < b3 <= cap
        alpha = threshold + (b3 - threshold) / 4
        delta = (b3 - alpha) / (cap - alpha)
        frontier = (b3 - threshold) / (cap - threshold)
        assert 0 < delta < frontier <= 1
        assert gamma < 2 * kappa * alpha
        tested += 1
    return tested


def check_log_time_ratio_thresholds() -> int:
    tested = 0
    cases = (
        (Q(1, 4), Q(2), Q(1, 8), Q(1, 10), Q(1, 100)),
        (Q(1, 2), Q(4), Q(6, 25), Q(1, 5), Q(9, 100)),
        (Q(1, 8), Q(1), Q(1, 16), Q(1, 40), Q(1, 200)),
    )
    for alpha, period, kappa, epsilon, gamma in cases:
        limit = (1 - epsilon) * alpha * 2 * kappa
        assert 0 < gamma < limit
        denominator = (1 - epsilon) * alpha - gamma / (2 * kappa)
        assert denominator > 0
        n_min = ceil(gamma * period / denominator)
        for n in (max(1, n_min), max(1, n_min) + 1, max(1, n_min) + 10):
            ratio = (1 - epsilon) * alpha * n / (Q(n, 1) / (2 * kappa) + period)
            assert ratio >= gamma
            tested += 1
    return tested


def check_localization_exponent() -> int:
    """Check both equivalent physical-radius localization bounds."""
    tested = 0
    periods = (Q(1, 2), Q(1), Q(3), Q(7))
    kappas = (Q(1, 16), Q(1, 8), Q(3, 16), Q(1, 5), Q(1, 4) - Q(1, 100))
    for period in periods:
        for kappa in kappas:
            beta = Q(1, 2) - 2 * kappa
            assert beta > 0
            assert beta / (2 * kappa) == Q(1, 1) / (4 * kappa) - 1
            n0 = int(2 * kappa * period) + 2
            phases = (Q(0), period / 5, 2 * period / 5, 4 * period / 5)
            for n in range(n0, n0 + 5):
                for phase in phases:
                    _, sigma = phase_shift(phase, n, kappa, period)
                    # r_out <= R_* sqrt(T) exp[-(1/(4*kappa)-1) n].
                    assert Q(n, 1) - sigma / 2 <= -(
                        Q(1, 1) / (4 * kappa) - 1
                    ) * n
                    # Equivalently r_out <= R_* sqrt(T) exp[-beta*sigma].
                    assert Q(n, 1) - sigma / 2 <= -beta * sigma
                    tested += 2
    return tested


def main() -> None:
    measure_cases = check_measure_extremizers()
    error_cases = check_constant_error_absorption()
    shift_cases = check_phase_shift_windows()
    localization_cases = check_localization_exponent()
    frontier_cases = check_coefficient_density_frontier()
    ratio_cases = check_log_time_ratio_thresholds()
    print("DSS localized positive-measure log-time transfer: exact-rational checks passed")
    print(f"measure/extremizer cases: {measure_cases}")
    print(f"constant-error absorption cases: {error_cases}")
    print(f"phase-shift/window cases: {shift_cases}")
    print(f"physical localization exponent cases: {localization_cases}")
    print(f"coefficient-density frontier cases: {frontier_cases}")
    print(f"optimized log-time ratio cases: {ratio_cases}")
    print("conditional optimized coefficient: b3/2, not an unconditional blow-up result")


if __name__ == "__main__":
    main()
