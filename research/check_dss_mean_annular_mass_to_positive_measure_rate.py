#!/usr/bin/env python3
"""Exact-rational checks for mean-annular-mass to positive-time transfer."""
from fractions import Fraction as Q


def ceil_fraction(value: Q) -> int:
    return -((-value.numerator) // value.denominator)


def phase_fraction(b3: Q, beta: Q, envelope: Q) -> Q:
    if not (Q(0) < beta < b3 <= envelope):
        raise ValueError("require 0 < beta < b3 <= envelope")
    return (b3 - beta) / (envelope - beta)


def check_phase_measure() -> int:
    cases = 0
    for envelope in (Q(1), Q(2), Q(10), Q(100)):
        for b3_fraction in (Q(1, 10), Q(1, 2), Q(9, 10)):
            b3 = envelope * b3_fraction
            for beta_fraction in (Q(1, 4), Q(1, 2), Q(3, 4), Q(9, 10)):
                beta = b3 * beta_fraction
                if beta <= 0 or beta >= b3:
                    continue
                delta = phase_fraction(b3, beta, envelope)
                assert 0 < delta < 1
                assert beta + (envelope - beta) * delta == b3
                cases += 1
    return cases


def check_similarity_schedule() -> int:
    cases = 0
    margin = Q(5, 3)
    for period in (Q(1, 2), Q(1), Q(7, 3), Q(10)):
        for kappa in (Q(1, 16), Q(1, 8), Q(3, 16), Q(63, 256)):
            for n in (10, 17, 100, 1000):
                target = (Q(n, 2) + margin) / kappa
                k = ceil_fraction(target / period)
                base = k * period
                assert target <= base < target + period
                for theta_fraction in (Q(0), Q(1, 7), Q(1, 2), Q(6, 7)):
                    theta = theta_fraction * period
                    s = base + theta
                    assert target <= s < target + 2 * period
                    assert Q(n, 2) - kappa * s <= -margin
                    cases += 1
    return cases


def check_positive_time_shell_density() -> int:
    cases = 0
    for period in (Q(1, 2), Q(1), Q(2), Q(7, 3), Q(10)):
        N = 100
        assert period < N
        # e^{-P} >= (1-P/N)^N, since e^{-P/N} >= 1-P/N.
        exp_negative_lower = (1 - period / N) ** N
        assert 0 < exp_negative_lower < 1
        for delta in (Q(1, 100), Q(1, 10), Q(1, 2), Q(9, 10)):
            density_lower = delta * exp_negative_lower
            assert density_lower > 0
            cases += 1
    return cases


def check_logarithmic_coefficient() -> int:
    cases = 0
    epsilon = Q(1, 2)
    for beta in (Q(1, 3), Q(2, 5), Q(5, 2), Q(7, 4)):
        p, q = beta.numerator, beta.denominator
        for kappa in (Q(1, 16), Q(1, 8), Q(3, 16)):
            previous = Q(0)
            for scale in (2, 4, 8, 16, 32, 64):
                n = q * scale**3 * p**2
                profile_norm = Q(scale * p)
                lower_norm = profile_norm - epsilon
                period = Q(7, 3)
                margin = Q(5, 3)
                target = (Q(n, 2) + margin) / kappa
                k = ceil_fraction(target / period)
                s_upper = target + 2 * period
                ratio_lower = lower_norm**3 / s_upper
                assert lower_norm > 0
                assert ratio_lower > previous
                assert ratio_lower < 2 * beta * kappa
                previous = ratio_lower
                cases += 1
    return cases


def check_invalid_domains() -> int:
    invalid = (
        (Q(0), Q(0), Q(1)),
        (Q(1), Q(1), Q(2)),
        (Q(2), Q(1), Q(1)),
        (Q(1), Q(0), Q(0)),
    )
    for b3, beta, envelope in invalid:
        try:
            phase_fraction(b3, beta, envelope)
        except ValueError:
            pass
        else:
            raise AssertionError((b3, beta, envelope))
    return len(invalid)


def main() -> None:
    phase_cases = check_phase_measure()
    schedule_cases = check_similarity_schedule()
    density_cases = check_positive_time_shell_density()
    coefficient_cases = check_logarithmic_coefficient()
    invalid_cases = check_invalid_domains()
    print("Mean annular mass to positive-measure blowup rate: exact-rational checks passed")
    print(f"phase-measure cases: {phase_cases}")
    print(f"similarity schedule cases: {schedule_cases}")
    print(f"positive time-shell density cases: {density_cases}")
    print(f"logarithmic coefficient cases: {coefficient_cases}")
    print(f"invalid-domain cases: {invalid_cases}")


if __name__ == "__main__":
    main()
