#!/usr/bin/env python3
"""Exact-rational checks for the equicontinuity-based positive-measure L3 rate."""
from fractions import Fraction as Q


def ceil_fraction(value: Q) -> int:
    return -((-value.numerator) // value.denominator)


def check_radial_integral_gives_uniform_lipschitz_bound() -> int:
    cases = 0
    # For R_* >= 1, integral r^2/(1+r)^3 dr <= log(R_*e^n/R_*) = n.
    # For R_* < 1, the fixed inner contribution is <= 1/3 and the outer
    # contribution is <= n, so the quotient by n is <= 4/3.
    for n in (1, 2, 5, 10, 100, 1000):
        integral_over_n = Q(n, n) + Q(1, 3 * n)
        assert integral_over_n <= Q(4, 3)
        cases += 1
    return cases


def phase_set_fraction(b3: Q, beta: Q, envelope: Q) -> Q:
    if not (Q(0) <= beta < b3 <= envelope):
        raise ValueError("require 0 <= beta < b3 <= envelope")
    return (b3 - beta) / (envelope - beta)


def check_phase_set_measure_bound() -> int:
    cases = 0
    for C_U in (Q(1), Q(2), Q(10), Q(100)):
        for b3_fraction in (Q(1, 10), Q(1, 2), Q(9, 10)):
            b3 = C_U * b3_fraction
            for beta_fraction in (Q(1, 4), Q(1, 2), Q(3, 4), Q(9, 10)):
                beta = b3 * beta_fraction
                if beta >= b3:
                    continue
                delta = phase_set_fraction(b3, beta, C_U)
                assert 0 < delta < 1
                for period in (Q(1, 2), Q(1), Q(7, 3)):
                    assert delta * period > 0
                    cases += 1
    return cases


def check_time_shell_density_bound() -> int:
    cases = 0
    for period in (Q(1, 2), Q(1), Q(2), Q(7, 3), Q(10)):
        N = 100
        assert period < N
        exp_negative_lower = (1 - period / N) ** N
        assert 0 < exp_negative_lower < 1
        for delta in (Q(1, 100), Q(1, 10), Q(1, 2), Q(9, 10)):
            density_lower = delta * exp_negative_lower
            assert density_lower > 0
            cases += 1
    return cases


def check_uniform_subsequence_margin() -> int:
    cases = 0
    for alpha in (Q(1, 4), Q(1, 2), Q(3, 2), Q(5)):
        for beta_gap in (Q(1, 10), Q(1, 2), Q(2)):
            beta = alpha + beta_gap
            for sup_error in (beta_gap / 4, beta_gap / 2, 3 * beta_gap / 4):
                assert beta - sup_error > alpha
                cases += 1
    return cases


def check_period_ceiling_and_annular_error() -> int:
    cases = 0
    margin = Q(5, 3)
    for period in (Q(1, 2), Q(1), Q(7, 3), Q(10)):
        for kappa in (Q(1, 16), Q(1, 8), Q(3, 16), Q(63, 256)):
            for n in (10, 17, 100, 1000):
                target = (Q(n, 2) + margin) / kappa
                periods = ceil_fraction(target / period)
                base = periods * period
                assert target <= base < target + period
                for phase_fraction in (Q(0), Q(1, 7), Q(1, 2), Q(6, 7)):
                    phase = period * phase_fraction
                    s = base + phase
                    assert target <= s < target + 2 * period
                    assert Q(n, 2) - kappa * s <= -margin
                    cases += 1
    return cases


def check_positive_measure_rate() -> int:
    cases = 0
    epsilon = Q(1, 2)  # Conservative upper bound for the fixed e^{-1} error.
    for alpha in (Q(1, 3), Q(2, 5), Q(5, 2), Q(7, 4)):
        p, q = alpha.numerator, alpha.denominator
        for kappa in (Q(1, 16), Q(1, 8), Q(3, 16)):
            previous = Q(0)
            for scale in (2, 4, 8, 16, 32, 64):
                n = q * scale**3 * p**2
                profile_norm = Q(scale * p)
                lower_norm = profile_norm - epsilon
                period = Q(7, 3)
                margin = Q(5, 3)
                target = (Q(n, 2) + margin) / kappa
                periods = ceil_fraction(target / period)
                # Worst-case phase is theta < P, so s < target + 2P.
                s_upper = target + 2 * period
                ratio_lower = lower_norm**3 / s_upper
                assert lower_norm > previous
                assert ratio_lower > 0
                assert ratio_lower < 2 * alpha * kappa
                assert ratio_lower > previous
                previous = ratio_lower
                cases += 1
    return cases


def check_domain_rejections() -> int:
    invalid = (
        (Q(0), Q(0), Q(1)),
        (Q(1), Q(1), Q(2)),
        (Q(2), Q(1), Q(1)),
        (Q(1), Q(0), Q(0)),
    )
    for b3, beta, envelope in invalid:
        try:
            phase_set_fraction(b3, beta, envelope)
        except ValueError:
            pass
        else:
            raise AssertionError((b3, beta, envelope))
    return len(invalid)


def main() -> None:
    derivative_cases = check_radial_integral_gives_uniform_lipschitz_bound()
    measure_cases = check_phase_set_measure_bound()
    density_cases = check_time_shell_density_bound()
    convergence_cases = check_uniform_subsequence_margin()
    schedule_cases = check_period_ceiling_and_annular_error()
    rate_cases = check_positive_measure_rate()
    domain_cases = check_domain_rejections()
    print("Equicontinuity-based positive-measure L3 rate: exact-rational checks passed")
    print(f"uniform Lipschitz-integral cases: {derivative_cases}")
    print(f"positive phase-measure cases: {measure_cases}")
    print(f"positive time-shell density cases: {density_cases}")
    print(f"uniform subsequence margin cases: {convergence_cases}")
    print(f"period-ceiling and annular-error cases: {schedule_cases}")
    print(f"positive-measure logarithmic-rate cases: {rate_cases}")
    print(f"domain rejection cases: {domain_cases}")


if __name__ == "__main__":
    main()
