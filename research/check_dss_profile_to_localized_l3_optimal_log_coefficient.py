#!/usr/bin/env python3
"""Exact-rational regression for the optimized DSS-to-localized L3 transfer."""
from fractions import Fraction as Q


def ceil_fraction(value: Q) -> int:
    """Exact ceiling without converting a Fraction to floating point."""
    return -((-value.numerator) // value.denominator)


def transfer_lower_bound(alpha: Q, kappa: Q) -> Q:
    if alpha <= 0 or kappa <= 0 or kappa >= Q(1, 4):
        raise ValueError("require alpha > 0 and 0 < kappa < 1/4")
    return 2 * alpha * kappa


def check_supremum_approaches_b_over_two() -> int:
    cases = 0
    for b in (Q(1, 100), Q(1, 8), Q(1, 2), Q(1), Q(7, 3), Q(100)):
        target = b / 2
        previous = Q(0)
        for m in (2, 3, 4, 8, 16, 32, 64, 128, 1024):
            alpha = b * (1 - Q(1, m))
            kappa = Q(1, 4) * (1 - Q(1, m))
            value = transfer_lower_bound(alpha, kappa)
            assert 0 < value < target
            assert value > previous
            assert target - value == target * (Q(2, m) - Q(1, m * m))
            previous = value
            cases += 1
        assert previous < target
        cases += 1
    return cases


def check_phase_aligned_minimal_delay() -> int:
    cases = 0
    m_kappa = Q(5, 3)
    for period in (Q(1, 2), Q(1), Q(7, 3), Q(10)):
        for kappa in (Q(1, 16), Q(1, 8), Q(3, 16), Q(63, 256)):
            for phase_fraction in (Q(1, 7), Q(1, 2), Q(6, 7)):
                phase = period * phase_fraction
                for n in (1, 2, 17, 1000):
                    target = (Q(n, 2) + m_kappa) / kappa
                    periods = ceil_fraction((target - phase) / period)
                    selected = phase + periods * period
                    assert periods >= 0
                    assert target <= selected < target + period
                    # The annular error exponent is n/2 - kappa*s <= -m_kappa.
                    assert Q(n, 2) - kappa * selected <= -m_kappa
                    cases += 1
    return cases


def check_bounded_error_is_lower_order() -> int:
    """Check the normalized cube-root lower bound tends to 2*alpha*kappa."""
    cases = 0
    fixed_error = Q(1, 2)  # A rational upper-envelope for the fixed e^{-1} error.
    m_kappa = Q(5, 3)
    period_overshoot = Q(2, 3)  # Any fixed value in [0, P) is sufficient.
    period = Q(7, 3)
    for alpha in (Q(1, 3), Q(2, 5), Q(5, 2), Q(7, 4)):
        p, q = alpha.numerator, alpha.denominator
        for kappa in (Q(1, 16), Q(1, 8), Q(3, 16), Q(63, 256)):
            previous = Q(0)
            for scale in (2, 4, 8, 16, 32, 64):
                # n is integral and alpha*n = (scale*p)^3 exactly.
                n = q * scale**3 * p**2
                profile_norm = Q(scale * p)
                selected_time = (Q(n, 2) + m_kappa) / kappa + period_overshoot
                target_coefficient = 2 * alpha * kappa
                ratio = (profile_norm - fixed_error) ** 3 / (
                    target_coefficient * selected_time
                )
                assert profile_norm > fixed_error
                assert 0 < ratio < 1
                assert ratio > previous
                previous = ratio
                cases += 1
            assert previous < 1
    return cases


def check_explicit_trace_coefficient() -> int:
    # c3^2 = L_trace^3/(32*pi*P), b3=c3/P, so
    # (b3/2)^2 = L_trace^3/(128*pi*P^3).
    # The common factor 1/pi is suppressed on both exact-rational sides.
    for trace in (Q(1, 3), Q(1, 2), Q(2), Q(7, 3)):
        for period in (Q(1, 2), Q(1), Q(3, 2), Q(4)):
            c3_squared = trace**3 / (32 * period)
            b3_squared = c3_squared / period**2
            optimized_squared = b3_squared / 4
            explicit_squared = trace**3 / (128 * period**3)
            assert optimized_squared == explicit_squared
    return 16


def check_parameter_domain() -> int:
    invalid = (
        (Q(0), Q(1, 8)),
        (Q(1), Q(0)),
        (Q(1), Q(1, 4)),
        (Q(-1), Q(1, 8)),
        (Q(1, 8), Q(-1, 4)),
    )
    for alpha, kappa in invalid:
        try:
            transfer_lower_bound(alpha, kappa)
        except ValueError:
            pass
        else:
            raise AssertionError((alpha, kappa))
    return len(invalid)


def main() -> None:
    supremum_cases = check_supremum_approaches_b_over_two()
    schedule_cases = check_phase_aligned_minimal_delay()
    asymptotic_cases = check_bounded_error_is_lower_order()
    coefficient_cases = check_explicit_trace_coefficient()
    domain_cases = check_parameter_domain()
    print("DSS-to-localized critical-L3 optimized transfer: exact-rational checks passed")
    print(f"open-parameter supremum cases: {supremum_cases}")
    print(f"phase-aligned delay cases: {schedule_cases}")
    print(f"bounded-error asymptotic cases: {asymptotic_cases}")
    print(f"explicit trace-coefficient cases: {coefficient_cases}")
    print(f"parameter-domain rejection cases: {domain_cases}")


if __name__ == "__main__":
    main()
