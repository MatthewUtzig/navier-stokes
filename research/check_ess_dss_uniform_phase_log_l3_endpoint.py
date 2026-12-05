#!/usr/bin/env python3
"""Exact-rational checks for the ESS/DSS uniform-phase L3 endpoint note.

This checks scaling exponents, trace-implied L3 mean constants,
periodic-mean lower bounds, tail-error integration, and fixed-radius
L6-to-L3 error absorption. It does not prove
the profile PDE, ESS theorem, characteristic limit, or physical stability.
"""
from fractions import Fraction as F
from math import isqrt


def periodic_integral_lower(mean: F, period: F, length: F) -> F:
    if mean <= 0 or period <= 0 or length < period:
        raise ValueError("mean and period must be positive; length >= period")
    full_periods = length // period
    return F(full_periods) * period * mean


def log_l3_cubed_lower(mean: F, log_radius: F, rho0: F,
                       period: F, integrated_error: F) -> F:
    if mean <= 0 or period <= 0 or integrated_error < 0:
        raise ValueError("invalid tail parameters")
    return mean * (log_radius - rho0 - period) - integrated_error


def choose_log_radius_for_target(mean: F, rho0: F, period: F,
                                 integrated_error: F, target: F) -> F:
    """Return L guaranteeing the profile L3 norm is at least 2*target."""
    if min(mean, period, target) <= 0 or integrated_error < 0:
        raise ValueError("invalid target parameters")
    return rho0 + period + (8 * target**3 + integrated_error) / mean


def rational_sqrt_lower(value: F, scale: int = 10**6) -> F:
    """Exact rational lower bound for sqrt(value), at denominator scale."""
    if value < 0 or scale <= 0:
        raise ValueError("invalid square-root input")
    numerator = isqrt((value.numerator * scale * scale) // value.denominator)
    return F(numerator, scale)


def trace_implied_l3_mean_lower(L: F, period: F) -> F:
    """Lower-bound mean(g3) using L=P*mean(g2), Holder, and pi<22/7."""
    if L <= 0 or period <= 0:
        raise ValueError("trace limit and period must be positive")
    # mean(g3)^2 >= L^3/(4*pi*period^3) > 7*L^3/(88*period^3).
    squared_lower = F(7, 88) * L**3 / period**3
    return rational_sqrt_lower(squared_lower)


def similarity_velocity_exponent(p: int | None) -> F:
    if p is None:
        return F(-1, 2)
    if p <= 0:
        raise ValueError("p must be positive or None for infinity")
    return F(-1, 2) + F(3, 2 * p)


def radial_lp_integrable(power: F, p: F) -> bool:
    if p <= 0:
        raise ValueError("p must be positive")
    return p * power + 2 < -1


def check_characteristic_orders() -> None:
    # F=rW; each r^-3 term in Delta W, W.grad W and grad q
    # becomes r^-2 in the characteristic residual.
    assert F(1) + F(-3) == F(-2)
    assert F(1) + F(-1) + F(-2) == F(-2)
    assert F(1) + F(-3) == F(-2)

    # G=0 gives W=O(r^-3); the assumed grad W=O(r^-2)
    # is enough for finite L2, L3 and gradient L2 tails.
    assert radial_lp_integrable(F(-3), F(2))
    assert radial_lp_integrable(F(-3), F(3))
    assert radial_lp_integrable(F(-2), F(2))

    # Pressure/velocity and viscous energy-flux surface powers vanish.
    assert F(2) + F(-2) + F(-3) == F(-3)
    assert F(2) + F(-3) + F(-2) == F(-3)


def check_periodic_mean_bound() -> int:
    checked = 0
    for mean, period in (
        (F(1, 7), F(1, 2)),
        (F(3, 5), F(2, 3)),
        (F(7, 4), F(5, 6)),
    ):
        for length in (
            period,
            period + F(1, 7),
            2 * period,
            3 * period + F(1, 11),
            10 * period + F(2, 5),
        ):
            lower = periodic_integral_lower(mean, period, length)
            assert lower >= mean * (length - period)
            checked += 1
    return checked


def check_log_tail_growth() -> int:
    cases = 0
    for mean, rho0, period, err in (
        (F(1, 5), F(0), F(1, 2), F(1, 7)),
        (F(3, 8), F(2), F(3, 4), F(1, 9)),
        (F(5, 3), F(1, 4), F(2, 5), F(7, 10)),
    ):
        previous = None
        for k in range(1, 20):
            log_r = rho0 + period + F(k, 2)
            lower = log_l3_cubed_lower(mean, log_r, rho0, period, err)
            if previous is not None:
                assert lower > previous
            previous = lower
            cases += 1
    return cases


def check_target_radius() -> int:
    cases = 0
    for mean, rho0, period, err, target in (
        (F(1, 5), F(0), F(1, 2), F(1, 7), F(2)),
        (F(3, 8), F(2), F(3, 4), F(1, 9), F(3, 2)),
        (F(5, 3), F(1, 4), F(2, 5), F(7, 10), F(5)),
    ):
        log_r = choose_log_radius_for_target(mean, rho0, period, err, target)
        lower = log_l3_cubed_lower(mean, log_r, rho0, period, err)
        assert lower >= 8 * target**3
        assert lower > 0
        cases += 1
    return cases


def check_trace_implied_mean() -> int:
    cases = 0
    for L, period in (
        (F(1, 3), F(2, 5)),
        (F(7, 4), F(5, 3)),
        (F(11, 8), F(3, 7)),
    ):
        mean_lower = trace_implied_l3_mean_lower(L, period)
        squared_rational_lower = F(7, 88) * L**3 / period**3
        assert mean_lower > 0
        assert mean_lower**2 <= squared_rational_lower
        log_r = choose_log_radius_for_target(
            mean_lower, F(1, 2), period / 2, F(2, 7), F(3)
        )
        profile_lower = log_l3_cubed_lower(
            mean_lower, log_r, F(1, 2), period / 2, F(2, 7)
        )
        assert profile_lower >= 8 * F(3)**3
        cases += 1
    return cases


def check_similarity_scaling() -> None:
    assert similarity_velocity_exponent(2) == F(1, 4)
    assert similarity_velocity_exponent(3) == F(0)
    assert similarity_velocity_exponent(6) == F(-1, 4)
    assert similarity_velocity_exponent(None) == F(-1, 2)

    # The L3 dilation is critical; local L6-to-L3 error scales like R^(1/2).
    assert F(3, 2 * 3) - F(1, 2) == 0
    assert F(3, 2) * (F(1, 3) - F(1, 6)) == F(1, 4)
    # ||grad u||_2 scales as tau^(-1/4), and its square times dt=tau ds
    # has the integrable factor tau^(1/2)=exp(-s/2).
    assert -F(1, 2) + 1 == F(1, 2)


def check_fixed_radius_error_absorption() -> int:
    # For a fixed radius R, C R^(1/2) exp(-kappa*s) tends to zero.
    # This checks representative exact-rational target/error choices;
    # existence of a sufficiently late s follows from kappa>0.
    cases = 0
    for c, sqrt_r, target in (
        (F(3), F(2), F(1, 4)),
        (F(5, 2), F(3), F(1, 2)),
        (F(7), F(4), F(2)),
    ):
        threshold = target / (c * sqrt_r)
        for decay in (threshold, threshold / 2, threshold / 10):
            assert c * sqrt_r * decay <= target
            cases += 1
    return cases


def main() -> None:
    check_characteristic_orders()
    periodic = check_periodic_mean_bound()
    growth = check_log_tail_growth()
    radii = check_target_radius()
    trace_means = check_trace_implied_mean()
    check_similarity_scaling()
    absorption = check_fixed_radius_error_absorption()
    print("ESS_DSS_UNIFORM_PHASE_LOG_L3_ENDPOINT=PASS")
    print(f"PASS: {periodic} exact periodic-mean interval bounds")
    print(f"PASS: {growth} monotone logarithmic-tail lower-bound cases")
    print(f"PASS: {radii} explicit target-radius selections")
    print(f"PASS: {trace_means} trace-to-L3 mean coefficient cases")
    print(f"PASS: {absorption} fixed-radius error-absorption cases")
    print("PASS: characteristic, finite-energy, flux and similarity exponents")
    print("NOTE: analytic profile hypotheses, ESS theorem and stability are not machine-verified")


if __name__ == "__main__":
    main()
