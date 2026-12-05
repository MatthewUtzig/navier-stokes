#!/usr/bin/env python3
"""Exact-rational checks for the moving-radius DSS L3 transfer theorem.

The rational checks cover phase-measure constants, Hölder powers, envelope
selection, radius caps, and critical scaling. Floating-point examples are
illustrations of logarithmic growth and shrinking physical radii only.
This script does not prove the PDE profile-tail or tracking hypotheses.
"""
from fractions import Fraction as F
from math import exp, log, sqrt


def phase_measure_lower(K: F, P: F, upper: F) -> F:
    if min(K, P, upper) <= 0:
        raise ValueError("K, P, and upper bound must be positive")
    if K > P * upper:
        raise ValueError("period-mean lower bound contradicts phasewise upper bound")
    delta = F(3, 4) * K / upper
    assert 0 < delta <= F(3, 4) * P
    return delta


def envelope(error_sup: F, n: int) -> F:
    if error_sup < 0 or n < 1:
        raise ValueError("error must be nonnegative and n positive")
    return max(error_sup, F(1, n + 1))


def check_phase_set_constants() -> int:
    cases = (
        (F(1, 10), F(2), F(1, 4)),
        (F(1, 3), F(5), F(1, 2)),
        (F(7, 10), F(2), F(1)),
        (F(3, 2), F(4), F(1)),
    )
    for K, P, upper in cases:
        delta = phase_measure_lower(K, P, upper)
        assert delta == F(3, 4) * K / upper
        assert delta / P <= F(3, 4)
    return len(cases)


def check_holder_and_critical_scaling() -> None:
    # |B_R|^(1/6) = |B_1|^(1/6) R^(3/6) = c R^(1/2).
    assert F(1, 3) - F(1, 6) == F(1, 6)
    assert 3 * F(1, 6) == F(1, 2)

    # Cubic Navier-Stokes similarity scaling is exactly critical in L3.
    assert 3 * F(-1, 2) + F(3, 2) == 0


def check_envelope_and_error_absorption() -> int:
    checked = 0
    for n in range(1, 101):
        errors = (
            F(0),
            F(1, n + 1),
            F(1, (n + 1) ** 2),
            F(1, 2 * n + 3),
        )
        for eta in errors:
            eps = envelope(eta, n)
            assert eps >= eta
            assert eps >= F(1, n + 1)
            assert eps <= F(2, n + 1)
            assert F(1, 1) / eps <= n + 1

            # eta/sqrt(eps) <= sqrt(eps) is equivalent to eta <= eps.
            assert eta * eta <= eps * eps
            checked += 1
    return checked


def check_logarithmic_lower_bound() -> int:
    # The selected eps_n tends to zero, so log(1/eps_n) diverges.
    cases = (
        lambda n: F(1, n + 1),
        lambda n: F(1, (n + 1) ** 2),
        lambda n: F(1, 2 * n + 3),
        lambda n: F(0),
    )
    checked = 0
    for error in cases:
        previous = 0.0
        for n in (10, 100, 1000, 10000):
            eps = envelope(error(n), n)
            value = log(1.0 / float(eps))
            assert value > 0.0
            assert value > previous
            previous = value
            checked += 1
    return checked


def check_shrinking_physical_annuli() -> int:
    # R_n <= R_* (n+1), while sqrt(tau) <= exp(-nP/2).
    checked = 0
    for P in (0.5, 1.0, 1.5, 2.0):
        values = [(n + 1) * exp(-n * P / 2.0)
                  for n in (10, 20, 40, 80)]
        assert all(values[i + 1] < values[i]
                   for i in range(len(values) - 1))
        assert values[-1] < 1e-6
        checked += len(values)
    return checked


def check_positive_time_measure() -> int:
    checked = 0
    for delta in (F(1, 10), F(1, 3), F(3, 4)):
        for P in (F(1), F(3, 2), F(4)):
            assert 0 < delta <= F(3, 4) * P
            for n in (1, 10, 100):
                lower = float(delta) * exp(-(n + 1) * float(P))
                assert lower > 0.0
                checked += 1
    return checked


def check_optional_exponential_floor() -> int:
    # For epsilon_n=max(eta_n, exp(-a*n*P)), any 0<a<1/2
    # still gives a shrinking physical annulus and vanishing L3 error.
    checked = 0
    for P in (0.5, 1.0, 2.0):
        for a in (0.05, 0.2, 0.45):
            assert 0.0 < a < 0.5
            for n in (10, 20, 40):
                eta = 2.0 * exp(-0.1 * n * float(P))
                eps = max(eta, exp(-a * n * float(P)))
                assert eps > 0.0
                error_factor = eta / sqrt(eps)
                assert error_factor <= sqrt(eps) + 1e-15
                physical_radius_cap = exp(-(0.5 - a) * n * float(P))
                assert physical_radius_cap > 0.0
                checked += 1
    return checked


def main() -> None:
    phase = check_phase_set_constants()
    check_holder_and_critical_scaling()
    envelope_cases = check_envelope_and_error_absorption()
    log_cases = check_logarithmic_lower_bound()
    radius_cases = check_shrinking_physical_annuli()
    time_cases = check_positive_time_measure()
    exp_cases = check_optional_exponential_floor()

    print(f"PASS: {phase} exact-rational phase-measure cases")
    print("PASS: finite-volume Holder exponent and critical L3 scaling")
    print(f"PASS: {envelope_cases} exact-rational error/radius cases")
    print(f"PASS: {log_cases} logarithmic lower-bound samples")
    print(f"PASS: {radius_cases} shrinking physical-annulus samples")
    print(f"PASS: {time_cases} positive physical-time measure samples")
    print(f"PASS: {exp_cases} optional exponential-floor samples")
    print("NOTE: profile-tail, DSS, and tracking hypotheses remain analytic.")


if __name__ == "__main__":
    main()
