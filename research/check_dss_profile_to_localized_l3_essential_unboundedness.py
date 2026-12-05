#!/usr/bin/env python3
"""Exact-rational checks for positive-measure-time DSS-to-physical-L3 transfer."""
from fractions import Fraction as Q


def ceil_fraction(value: Q) -> int:
    return -((-value.numerator) // value.denominator)


def choose_block_period(M: int, kappa: Q, period: Q, margin: Q) -> tuple[int, Q]:
    if M < 1 or kappa <= 0 or period <= 0 or margin <= 0:
        raise ValueError("invalid block/time parameters")
    target = (Q(M, 2) + margin) / kappa
    periods = ceil_fraction(target / period)
    return periods, periods * period


def check_phase_measure_bound() -> int:
    cases = 0
    for C_U in (Q(1), Q(2), Q(5), Q(20)):
        for b3 in (C_U / 10, C_U / 2, 9 * C_U / 10):
            for alpha_fraction in (Q(1, 4), Q(1, 2), Q(3, 4)):
                alpha = b3 * alpha_fraction
                delta = (b3 - alpha) / (C_U - alpha)
                assert 0 < delta < 1
                for period in (Q(1, 2), Q(1), Q(3)):
                    finite_block_measure = delta * period / 2
                    assert finite_block_measure > 0
                    cases += 1
    return cases


def check_common_period_shift_controls_every_annulus() -> int:
    cases = 0
    margin = Q(5, 3)
    for period in (Q(1, 2), Q(1), Q(7, 3), Q(10)):
        for kappa in (Q(1, 16), Q(1, 8), Q(3, 16), Q(63, 256)):
            for N in (1, 2, 17, 1000):
                for M in (N, N + 3, 2 * N + 11, N * N + 7):
                    periods, base_time = choose_block_period(M, kappa, period, margin)
                    assert periods >= 0
                    target = (Q(M, 2) + margin) / kappa
                    assert target <= base_time < target + period
                    for phase_fraction in (Q(0), Q(1, 7), Q(1, 2), Q(6, 7)):
                        phase = period * phase_fraction
                        similarity_time = phase + base_time
                        assert base_time <= similarity_time < base_time + period
                        assert kappa * similarity_time >= Q(M, 2) + margin
                        for n in (N, (N + M) // 2, M):
                            assert N <= n <= M
                            # The annular error exponent n/2 - kappa*s is <= -margin.
                            assert Q(n, 2) - kappa * similarity_time <= -margin
                            cases += 1
    return cases


def check_positive_physical_time_measure() -> int:
    cases = 0
    for delta in (Q(1, 1000), Q(1, 20), Q(1, 2), Q(9, 10)):
        for period in (Q(1, 2), Q(1), Q(7, 3), Q(5)):
            phase_measure = delta * period
            block_measure = phase_measure / 2
            assert block_measure > 0
            for M in (1, 10, 1000, 10**6):
                periods, base_time = choose_block_period(M, Q(1, 8), period, Q(2))
                # The exact physical measure is at least
                # exp(-(periods+1)*P) * block_measure, strictly positive.
                assert periods >= 0
                assert base_time >= 0
                assert block_measure > 0
                cases += 1
    return cases


def check_lower_bound_grows_without_a_rate_assumption() -> int:
    cases = 0
    epsilon = Q(1, 2)  # Larger than e^{-1}, hence a conservative fixed error.
    for alpha in (Q(1, 3), Q(2, 5), Q(5, 2), Q(7, 4)):
        p, q = alpha.numerator, alpha.denominator
        previous = Q(0)
        for scale in (2, 4, 8, 16, 32, 64, 128):
            # N is integral and alpha*N = (scale*p)^3 exactly.
            N = q * scale**3 * p**2
            profile_norm = Q(scale * p)
            lower_bound = profile_norm - epsilon
            assert N >= 1
            assert lower_bound > previous
            previous = lower_bound
            cases += 1
    return cases


def check_block_endpoint_can_destroy_a_fixed_log_rate() -> int:
    """M_N may grow like N^2, so this block proof gives no universal N/s rate."""
    cases = 0
    for kappa in (Q(1, 16), Q(1, 8), Q(3, 16)):
        previous = Q(1)
        for N in (10, 20, 40, 80, 160, 320):
            M = N * N
            lower_time = (Q(M, 2) + 1) / kappa
            ratio_upper = Q(N, 1) / lower_time
            assert ratio_upper > 0
            assert ratio_upper < previous
            assert ratio_upper <= 2 * kappa / N
            previous = ratio_upper
            cases += 1
    return cases


def check_parameter_domain() -> int:
    invalid = (
        (0, Q(1, 8), Q(1), Q(1)),
        (1, Q(0), Q(1), Q(1)),
        (1, Q(1, 8), Q(0), Q(1)),
        (1, Q(1, 8), Q(1), Q(0)),
    )
    for M, kappa, period, margin in invalid:
        try:
            choose_block_period(M, kappa, period, margin)
        except ValueError:
            pass
        else:
            raise AssertionError((M, kappa, period, margin))
    return len(invalid)


def main() -> None:
    measure_cases = check_phase_measure_bound()
    schedule_cases = check_common_period_shift_controls_every_annulus()
    physical_measure_cases = check_positive_physical_time_measure()
    growth_cases = check_lower_bound_grows_without_a_rate_assumption()
    no_rate_cases = check_block_endpoint_can_destroy_a_fixed_log_rate()
    domain_cases = check_parameter_domain()
    print("DSS positive-measure-time essential-unboundedness transfer: exact-rational checks passed")
    print(f"phase-measure lower-bound cases: {measure_cases}")
    print(f"common-period annular-error cases: {schedule_cases}")
    print(f"positive physical-time measure cases: {physical_measure_cases}")
    print(f"unbounded lower-bound cases: {growth_cases}")
    print(f"no-universal-log-rate cases: {no_rate_cases}")
    print(f"parameter-domain rejection cases: {domain_cases}")


if __name__ == "__main__":
    main()
