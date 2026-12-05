#!/usr/bin/env python3
"""Exact-rational geometry/algebra checks for continuous-scale DSS L3 transfer.

This checks phase-window geometry, Fubini overlap, the cubic error inequality,
and coefficient bookkeeping. It does not verify the PDE stability estimate,
profile trace theorem, or the continuous analytic Fubini argument.
"""
from fractions import Fraction as Q
from math import ceil
from itertools import product


def phase_shift(r: Q, phase: Q, kappa: Q, period: Q) -> Q:
    if r <= 0 or not (0 <= phase < period) or not (0 < kappa < Q(1, 4)):
        raise ValueError("invalid scale, phase, or stability exponent")
    target = r / (2 * kappa)
    m = ceil((target - phase) / period)
    sigma = phase + m * period
    assert target <= sigma < target + period
    return sigma


def phase_image_intervals(r: Q, kappa: Q, period: Q):
    target = r / (2 * kappa)
    m = target // period
    a = target - m * period
    if a == 0:
        return [(target, target + period)]
    split = (m + 1) * period
    return [(target, split), (split, target + period)]


def check_phase_windows() -> int:
    tested = 0
    periods = (Q(1, 3), Q(1, 2), Q(1), Q(3, 2), Q(3), Q(7))
    kappas = (Q(1, 16), Q(1, 8), Q(3, 16), Q(1, 5), Q(1, 4) - Q(1, 100))
    for period, kappa, r in product(periods, kappas, (Q(1), Q(3), Q(10), Q(25))):
        target = r / (2 * kappa)
        intervals = phase_image_intervals(r, kappa, period)
        assert intervals[0][0] == target
        assert intervals[-1][1] == target + period
        assert sum(hi - lo for lo, hi in intervals) == period
        for (lo1, hi1), (lo2, hi2) in zip(intervals, intervals[1:]):
            assert hi1 == lo2
        phases = (Q(0), period / 7, 2 * period / 7, 5 * period / 7, period - Q(1, 1000))
        images = [phase_shift(r, s, kappa, period) for s in phases]
        assert len(images) == len(set(images))
        assert all(target <= x < target + period for x in images)
        tested += len(phases) + len(intervals)
    return tested


def overlap_length(sigma: Q, r0: Q, upper: Q, kappa: Q, period: Q) -> Q:
    # sigma in [r/(2k), r/(2k)+P) iff r in (2k(sigma-P), 2k sigma].
    lo = max(r0, 2 * kappa * (sigma - period))
    hi = min(upper, 2 * kappa * sigma)
    return max(Q(0), hi - lo)


def check_fubini_overlap() -> int:
    tested = 0
    periods = (Q(1, 3), Q(1), Q(3, 2), Q(4), Q(9))
    kappas = (Q(1, 16), Q(1, 8), Q(3, 16), Q(1, 4) - Q(1, 1000))
    for period, kappa in product(periods, kappas):
        r0, upper = Q(7, 3), Q(137, 5)
        sigmas = (
            Q(0), r0 / (2 * kappa), upper / (2 * kappa),
            upper / (2 * kappa) + period,
            (2 * r0 + upper) / (6 * kappa) + period / 3,
            (3 * r0 + 2 * upper) / (10 * kappa) + period / 2,
        )
        for sigma in sigmas:
            length = overlap_length(sigma, r0, upper, kappa, period)
            assert 0 <= length <= 2 * kappa * period
            tested += 1
    return tested


def check_cubic_error_inequality() -> int:
    tested = 0
    values = (Q(0), Q(1, 100), Q(1, 4), Q(1), Q(3), Q(10))
    for x, c in product(values, values):
        lhs = max(Q(0), x - c) ** 3
        rhs = x ** 3 - 3 * c * x ** 2
        assert lhs >= rhs
        tested += 1
    return tested


def check_coefficient_and_error_orders() -> int:
    tested = 0
    b3_values = (Q(1, 100), Q(1, 4), Q(1), Q(7, 3))
    epsilons = (Q(1, 10), Q(1, 100), Q(1, 1000), Q(1, 10000))
    for b3, eps in product(b3_values, epsilons):
        kappa = Q(1, 4) - eps
        coefficient = (b3 / (4 * kappa)) * (2 * kappa) ** 2
        assert coefficient == b3 * kappa
        assert coefficient < b3 / 4
        tested += 1
    assert Q(5, 3) < Q(2)
    return tested + 1


def check_similarity_scaling() -> int:
    # ||tau^-1/2 U(x/sqrt(tau))||_3^3 has scale tau^-3/2 * tau^3/2 = 1.
    velocity_amplitude_power = Q(-3, 2)
    volume_power = Q(3, 2)
    assert velocity_amplitude_power + volume_power == 0
    return 1


def main() -> None:
    phase = check_phase_windows()
    overlap = check_fubini_overlap()
    cubic = check_cubic_error_inequality()
    coefficient = check_coefficient_and_error_orders()
    scaling = check_similarity_scaling()
    print("continuous-scale DSS quadratic L3 lower bound: exact-rational checks passed")
    print(f"phase-window geometry cases: {phase}")
    print(f"Fubini overlap cases: {overlap}")
    print(f"cubic reverse-triangle inequality cases: {cubic}")
    print(f"leading coefficient/error-order cases: {coefficient}")
    print(f"critical L3 scaling cases: {scaling}")
    print("conditional leading coefficient: b3/4")
    print("LIMIT: no PDE profile, stability estimate, pressure trace, or blow-up theorem verified")


if __name__ == "__main__":
    main()
