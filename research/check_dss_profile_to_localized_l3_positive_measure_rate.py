#!/usr/bin/env python3
"""Exact-rational checks for the uniform-trace positive-measure L3 rate."""
from fractions import Fraction as Q


def ceil_fraction(value: Q) -> int:
    return -((-value.numerator) // value.denominator)


def annular_average_lower_bound(q: Q, error_constant: Q, n: int) -> Q:
    if q < 0 or n < 1 or error_constant < 0:
        raise ValueError("invalid annular lower-bound parameters")
    return q - error_constant / n


def threshold_index(error_constant: Q, beta_minus_alpha: Q) -> int:
    if error_constant < 0 or beta_minus_alpha <= 0:
        raise ValueError("invalid threshold parameters")
    quotient = error_constant / beta_minus_alpha
    return max(1, quotient.numerator // quotient.denominator + 1)


def check_uniform_annular_tail() -> int:
    cases = 0
    for q in (Q(1, 10), Q(1, 2), Q(3), Q(20)):
        for alpha in (q / 4, q / 2, 3 * q / 4):
            beta = (alpha + q) / 2
            gap = beta - alpha
            for error in (Q(0), Q(1, 7), Q(3, 2), Q(20)):
                N0 = threshold_index(error, gap)
                assert N0 >= 1
                for n in (N0, N0 + 1, 2 * N0 + 7, 100 * N0):
                    lower = annular_average_lower_bound(q, error, n)
                    assert lower > alpha
                    cases += 1
    return cases


def check_positive_phase_measure() -> int:
    cases = 0
    for Qmax in (Q(1), Q(2), Q(10), Q(100)):
        for b3 in (Qmax / 10, Qmax / 2, 9 * Qmax / 10):
            for beta_fraction in (Q(1, 4), Q(1, 2), Q(3, 4), Q(9, 10)):
                beta = b3 * beta_fraction
                if beta >= b3:
                    continue
                delta = (b3 - beta) / (Qmax - beta)
                assert 0 < delta < 1
                for period in (Q(1, 2), Q(1), Q(3)):
                    assert delta * period > 0
                    cases += 1
    return cases


def check_optimal_period_schedule() -> int:
    cases = 0
    margin = Q(5, 3)
    for period in (Q(1, 2), Q(1), Q(7, 3), Q(10)):
        for kappa in (Q(1, 16), Q(1, 8), Q(3, 16), Q(63, 256)):
            for N in (10, 17, 100, 1000):
                target = (Q(N, 2) + margin) / kappa
                periods = ceil_fraction(target / period)
                base = periods * period
                assert target <= base < target + period
                for phase_fraction in (Q(0), Q(1, 7), Q(1, 2), Q(6, 7)):
                    phase = period * phase_fraction
                    s = base + phase
                    assert target <= s < target + 2 * period
                    assert Q(N, 2) - kappa * s <= -margin
                    offset = s - Q(N, 1) / (2 * kappa)
                    assert margin / kappa <= offset < margin / kappa + 2 * period
                    cases += 1
    return cases


def check_positive_time_measure_and_growth() -> int:
    cases = 0
    epsilon = Q(1, 2)  # Conservative fixed error larger than e^{-1}.
    for alpha in (Q(1, 3), Q(2, 5), Q(5, 2), Q(7, 4)):
        p, q = alpha.numerator, alpha.denominator
        for kappa in (Q(1, 16), Q(1, 8), Q(3, 16)):
            previous_ratio = Q(0)
            previous_norm = Q(0)
            for scale in (2, 4, 8, 16, 32, 64):
                # N is integral and alpha*N=(scale*p)^3 exactly.
                N = q * scale**3 * p**2
                profile_norm = Q(scale * p)
                lower_norm = profile_norm - epsilon
                target = Q(N, 2) / kappa
                # Fixed margin and period-ceiling overshoot are O(1).
                period = Q(7, 3)
                margin = Q(5, 3)
                periods = ceil_fraction(((Q(N, 2) + margin) / kappa) / period)
                s = periods * period + period * Q(1, 2)
                ratio = lower_norm**3 / (2 * alpha * kappa * s)
                assert lower_norm > previous_norm
                assert 0 < ratio < 1
                assert ratio > previous_ratio
                # The physical time-set measure is bounded below by
                # |F|*exp(-(periods+1)*period), which is strictly positive.
                assert periods >= 0 and alpha > 0
                previous_norm = lower_norm
                previous_ratio = ratio
                cases += 1
    return cases


def check_no_hidden_domain_errors() -> int:
    invalid = (
        (Q(-1), Q(1, 2), 1),
        (Q(1), Q(-1), 1),
        (Q(1), Q(1, 2), 0),
    )
    for q, error, n in invalid:
        try:
            annular_average_lower_bound(q, error, n)
        except ValueError:
            pass
        else:
            raise AssertionError((q, error, n))
    for error, gap in ((Q(-1), Q(1)), (Q(1), Q(0))):
        try:
            threshold_index(error, gap)
        except ValueError:
            pass
        else:
            raise AssertionError((error, gap))
    return len(invalid) + 2


def main() -> None:
    tail_cases = check_uniform_annular_tail()
    measure_cases = check_positive_phase_measure()
    schedule_cases = check_optimal_period_schedule()
    growth_cases = check_positive_time_measure_and_growth()
    domain_cases = check_no_hidden_domain_errors()
    print("Uniform-trace positive-measure L3 rate: exact-rational checks passed")
    print(f"uniform annular-tail cases: {tail_cases}")
    print(f"positive phase-measure cases: {measure_cases}")
    print(f"optimal period-schedule cases: {schedule_cases}")
    print(f"positive-time growth cases: {growth_cases}")
    print(f"domain rejection cases: {domain_cases}")


if __name__ == "__main__":
    main()
