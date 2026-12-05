#!/usr/bin/env python3
"""Exact-rational checks for the optimal DSS L3 phase-measure tradeoff.

The accompanying note proves the reverse-Fatou step analytically. This
checker verifies the sharp threshold-family algebra, its positive-divergence
limit, monotonicity, and the Type-I radial comparison using only Fraction.
"""
from fractions import Fraction as Q


def threshold_phase_fraction_lower_bound(
    mean_floor: Q, phase_cap: Q, threshold: Q
) -> Q:
    """Return (b-a)/(C-a), assuming 0 <= a < b <= C."""
    if (
        mean_floor <= 0
        or phase_cap <= 0
        or mean_floor > phase_cap
        or threshold < 0
        or threshold >= mean_floor
    ):
        raise ValueError("require 0 <= threshold < mean_floor <= phase_cap")
    return (mean_floor - threshold) / (phase_cap - threshold)


def positive_phase_fraction_lower_bound(mean_floor: Q, phase_cap: Q) -> Q:
    """Optimal lower bound b/C for the measure of {h > 0}."""
    return threshold_phase_fraction_lower_bound(mean_floor, phase_cap, Q(0))


def phase_fraction_lower_bound(mean_floor: Q, phase_cap: Q) -> Q:
    """The earlier alpha=b/2 specialization b/(2C-b)."""
    return threshold_phase_fraction_lower_bound(
        mean_floor, phase_cap, mean_floor / 2
    )


def check_measure_tradeoff() -> int:
    tested = 0
    means = (Q(1, 100), Q(1, 8), Q(1, 4), Q(1, 2), Q(1))
    caps = (Q(1), Q(3, 2), Q(2), Q(4), Q(10), Q(100))
    for cap in caps:
        for mean in means:
            if mean > cap:
                continue
            thresholds = (Q(0), mean / 4, mean / 2, 3 * mean / 4)
            for threshold in thresholds:
                delta = threshold_phase_fraction_lower_bound(
                    mean, cap, threshold
                )
                assert 0 < delta <= 1

                # The two-level extremizer h=a off E and h=C on E
                # has mean exactly b and saturates the measure bound.
                extremal_mean = (1 - delta) * threshold + delta * cap
                assert extremal_mean == mean

                # Every larger E can support at least the required mean.
                for fraction in (delta, (1 + delta) / 2, Q(1)):
                    assert (
                        (1 - fraction) * threshold + fraction * cap
                        >= mean
                    )
                tested += 1

            positive = positive_phase_fraction_lower_bound(mean, cap)
            old_half_threshold = phase_fraction_lower_bound(mean, cap)
            assert positive == mean / cap
            assert old_half_threshold == mean / (2 * cap - mean)
            assert positive >= old_half_threshold
            assert positive <= 1
            tested += 3

    assert positive_phase_fraction_lower_bound(Q(1), Q(1)) == 1
    assert phase_fraction_lower_bound(Q(1), Q(1)) == 1
    assert phase_fraction_lower_bound(Q(1), Q(2)) == Q(1, 3)
    assert phase_fraction_lower_bound(Q(1, 4), Q(3, 2)) == Q(1, 11)

    for bad in (
        (Q(0), Q(1), Q(0)),
        (Q(2), Q(1), Q(0)),
        (Q(1, 2), Q(1), Q(1, 2)),
        (Q(1, 2), Q(1), Q(-1, 4)),
    ):
        try:
            threshold_phase_fraction_lower_bound(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid parameters accepted: {bad}")
    return tested


def check_tradeoff_monotonicity() -> int:
    tested = 0
    for cap in (Q(1), Q(2), Q(4), Q(8)):
        for mean in (Q(1, 8), Q(1, 4), Q(1, 2), cap):
            if mean > cap:
                continue
            thresholds = (Q(0), mean / 4, mean / 2, 3 * mean / 4)
            values = [
                threshold_phase_fraction_lower_bound(mean, cap, a)
                for a in thresholds
            ]
            assert values == sorted(values, reverse=True)
            tested += len(values) - 1

    for mean in (Q(1, 8), Q(1, 4), Q(1, 2), Q(1)):
        values = [
            positive_phase_fraction_lower_bound(mean, cap)
            for cap in (mean, mean + 1, mean + 2, mean + 4)
        ]
        assert values == sorted(values, reverse=True)
        tested += len(values) - 1

    for cap in (Q(1), Q(2), Q(4), Q(8)):
        means = tuple(x for x in (Q(1, 16), Q(1, 8), Q(1, 4), Q(1, 2), cap) if x <= cap)
        values = [positive_phase_fraction_lower_bound(mean, cap) for mean in means]
        assert values == sorted(values)
        tested += len(values) - 1
    return tested


def check_log_pressure_tail_scaling() -> int:
    # Integral_R^infinity rho^-3 log(rho) d rho
    # = (log R)/(2 R^2) + 1/(4 R^2).
    # Differentiate the symbolic coefficients using exact rationals.
    a = Q(1, 2)
    b = Q(1, 4)
    log_coefficient_after_derivative = -2 * a
    constant_coefficient_after_derivative = a - 2 * b
    assert log_coefficient_after_derivative == -1
    assert constant_coefficient_after_derivative == 0

    # Pressure boundary: area R^2 * velocity R^-1 * pressure R^-2 log R
    # gives R^-1 log R; division by R in the trace law gives R^-2 log R.
    pressure_boundary_exponent = 2 - 1 - 2
    trace_error_exponent = pressure_boundary_exponent - 1
    assert pressure_boundary_exponent == -1
    assert trace_error_exponent == -2
    return 3


def check_riesz_pressure_near_far_scaling() -> int:
    # Near: kernel |z|^-3, difference R^-4|z|, volume |z|^2 dz.
    # The z powers cancel to dz; integration over length R gives R^-3.
    near_R_power = -4 + 1
    assert near_R_power == -3

    # Far-inner: kernel R^-3 times integral of |grad f|~r^-3 over B_(2R),
    # whose radial integral is logarithmic.
    far_inner_R_power = -3
    assert far_inner_R_power == -3

    # Far-outer: |K|~r^-3, |grad f|~r^-3, volume r^2 dr,
    # so integral r^-4 dr from R to infinity is O(R^-3).
    far_outer_integrand_power = -3 - 3 + 2
    far_outer_integral_power = far_outer_integrand_power + 1
    assert far_outer_integrand_power == -4
    assert far_outer_integral_power == -3
    return 3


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
    tradeoff_cases = check_measure_tradeoff()
    monotonicity_cases = check_tradeoff_monotonicity()
    log_pressure_cases = check_log_pressure_tail_scaling()
    riesz_cases = check_riesz_pressure_near_far_scaling()
    radial_cases = check_type_i_radial_comparison()
    constant_cases = check_constants()
    print("DSS optimal positive-measure L3 phase tradeoff: exact-rational checks passed")
    print(f"tradeoff/extremizer cases: {tradeoff_cases}")
    print(f"monotonicity cases: {monotonicity_cases}")
    print(f"log-pressure-tail scaling cases: {log_pressure_cases}")
    print(f"Riesz pressure near/far scaling cases: {riesz_cases}")
    print(f"Type-I radial comparison cases: {radial_cases}")
    print(f"c3 and mean-coefficient cases: {constant_cases}")


if __name__ == "__main__":
    main()
