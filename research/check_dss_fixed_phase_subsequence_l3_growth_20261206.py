#!/usr/bin/env python3
"""Exact-rational constant checks for the fixed-phase DSS limsup lemma."""
from fractions import Fraction


def phase_threshold(K: Fraction, P: Fraction) -> Fraction:
    if K <= 0 or P <= 0:
        raise ValueError("K and P must be positive")
    return K / (2 * P)


def phase_measure_lower_bound(K: Fraction, M: Fraction, P: Fraction) -> Fraction:
    if K <= 0 or M <= 0 or P <= 0:
        raise ValueError("K, M, and P must be positive")
    if M * P < K:
        raise ValueError("uniform upper bound M is incompatible with integral lower bound K")
    return K / (2 * M)


def stability_gap(kappa: Fraction, a: Fraction) -> Fraction:
    if kappa <= 0 or a <= 0 or a >= 2 * kappa:
        raise ValueError("require 0 < a < 2*kappa")
    return kappa - a / 2


def test_phase_threshold_and_measure_are_positive():
    K, P, M = Fraction(3, 2), Fraction(2), Fraction(5)
    assert phase_threshold(K, P) == Fraction(3, 8)
    assert phase_measure_lower_bound(K, M, P) == Fraction(3, 20)


def test_measure_bound_respects_period_capacity():
    K, P, M = Fraction(7, 3), Fraction(4), Fraction(2)
    delta = phase_measure_lower_bound(K, M, P)
    assert 0 < delta <= P / 2
    assert M * P >= K


def test_stability_gap_is_strictly_positive():
    assert stability_gap(Fraction(3, 4), Fraction(1)) == Fraction(1, 4)
    assert stability_gap(Fraction(10), Fraction(19)) == Fraction(1, 2)


def test_endpoint_choice_rejected():
    for a in (Fraction(0), Fraction(2), Fraction(3)):
        try:
            stability_gap(Fraction(1), a)
        except ValueError:
            pass
        else:
            raise AssertionError("non-strict stability choice accepted")


def test_incompatible_upper_and_lower_bounds_rejected():
    try:
        phase_measure_lower_bound(Fraction(3), Fraction(1), Fraction(2))
    except ValueError:
        pass
    else:
        raise AssertionError("incompatible integral and pointwise bounds accepted")


if __name__ == "__main__":
    tests = [
        test_phase_threshold_and_measure_are_positive,
        test_measure_bound_respects_period_capacity,
        test_stability_gap_is_strictly_positive,
        test_endpoint_choice_rejected,
        test_incompatible_upper_and_lower_bounds_rejected,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
