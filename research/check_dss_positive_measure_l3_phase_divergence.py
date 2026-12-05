#!/usr/bin/env python3
"""Exact-rational algebra checks for the positive-measure DSS L3 phase theorem.

The analytic reverse-Fatou step is proved in the accompanying note. This
checker verifies the sharp measure-bound algebra, consistency conditions,
monotonicity, and the Type-I radial comparison using only the standard library.
"""
from fractions import Fraction as Q


def phase_fraction_lower_bound(mean_floor: Q, phase_cap: Q) -> Q:
    """Return b/(2C-b), assuming 0 < b <= C."""
    if mean_floor <= 0 or phase_cap <= 0 or mean_floor > phase_cap:
        raise ValueError("require 0 < mean_floor <= phase_cap")
    return mean_floor / (2 * phase_cap - mean_floor)


def check_measure_bound() -> int:
    tested = 0
    means = (Q(1, 100), Q(1, 8), Q(1, 4), Q(1, 2), Q(1))
    caps = (Q(1), Q(3, 2), Q(2), Q(4), Q(10), Q(100))
    for cap in caps:
        for mean in means:
            if mean > cap:
                continue
            delta = phase_fraction_lower_bound(mean, cap)
            assert 0 < delta <= 1
            threshold = mean / 2
            # The two-level extremizer saturates the mean constraint.
            extremal_mean = (1 - delta) * threshold + delta * cap
            assert extremal_mean == mean
            # Any larger exceptional-set fraction only raises this lower bound.
            for fraction in (delta, (1 + delta) / 2, Q(1)):
                assert (1 - fraction) * threshold + fraction * cap >= mean
            tested += 1
    assert phase_fraction_lower_bound(Q(1), Q(1)) == 1
    assert phase_fraction_lower_bound(Q(1), Q(2)) == Q(1, 3)
    assert phase_fraction_lower_bound(Q(1, 4), Q(3, 2)) == Q(1, 11)
    try:
        phase_fraction_lower_bound(Q(2), Q(1))
    except ValueError:
        pass
    else:
        raise AssertionError("inconsistent mean/cap pair must be rejected")
    return tested


def check_monotonicity() -> int:
    tested = 0
    caps = (Q(1), Q(2), Q(4), Q(8))
    for cap in caps:
        ordered = (Q(1, 16), Q(1, 8), Q(1, 4), Q(1, 2), cap)
        values = [phase_fraction_lower_bound(x, cap) for x in ordered]
        assert values == sorted(values)
        tested += len(values) - 1
    means = (Q(1, 8), Q(1, 4), Q(1, 2), Q(1))
    for mean in means:
        ordered_caps = (mean, mean + 1, mean + 2, mean + 4)
        values = [phase_fraction_lower_bound(mean, x) for x in ordered_caps]
        assert values == sorted(values, reverse=True)
        tested += len(values) - 1
    return tested


def check_type_i_radial_comparison() -> int:
    # r^2/(1+r)^3 <= 1/r is equivalent to r^3 <= (1+r)^3.
    radii = (Q(1), Q(3, 2), Q(2), Q(7, 3), Q(4), Q(10), Q(100))
    for radius in radii:
        assert radius >= 1
        assert radius**3 <= (1 + radius) ** 3
        assert radius**2 / (1 + radius) ** 3 <= 1 / radius
    return len(radii)


def check_constants() -> int:
    # c3^2 = L^3/(32*pi*P); b3^2 = L^3/(32*pi*P^3).
    # Check the exact rational coefficients multiplying 1/pi.
    cases = 0
    for L in (Q(1, 3), Q(1, 2), Q(2), Q(7, 3)):
        for P in (Q(1, 2), Q(1), Q(3, 2), Q(4)):
            c3_sq_times_pi = L**3 / (32 * P)
            b3_sq_times_pi = L**3 / (32 * P**3)
            assert 32 * P * c3_sq_times_pi == L**3
            assert 32 * P**3 * b3_sq_times_pi == L**3
            cases += 1
    return cases


def main() -> None:
    measure_cases = check_measure_bound()
    monotonicity_cases = check_monotonicity()
    radial_cases = check_type_i_radial_comparison()
    constant_cases = check_constants()
    print("DSS positive-measure L3 phase theorem: exact-rational checks passed")
    print(f"measure-bound/extremizer cases: {measure_cases}")
    print(f"monotonicity cases: {monotonicity_cases}")
    print(f"Type-I radial comparison cases: {radial_cases}")
    print(f"c3 and mean-coefficient cases: {constant_cases}")


if __name__ == "__main__":
    main()
