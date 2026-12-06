#!/usr/bin/env python3
"""Exact-rational checks for the DSS phase-measure/growth tradeoff."""
from fractions import Fraction


def phase_measure_fraction(theta: Fraction, K: Fraction, M: Fraction, P: Fraction) -> Fraction:
    if not (0 < theta < 1) or K <= 0 or M <= 0 or P <= 0:
        raise ValueError("require 0<theta<1 and K,M,P>0")
    if M * P < K:
        raise ValueError("incompatible normalized upper/lower bounds")
    return (1 - theta) * K / M


def normalized_growth_cube(theta: Fraction, K: Fraction, a: Fraction) -> Fraction:
    if not (0 < theta < 1) or K <= 0 or a <= 0:
        raise ValueError("require 0<theta<1 and K,a>0")
    return theta * K * a


def tradeoff_product(theta: Fraction, K: Fraction, M: Fraction, P: Fraction, a: Fraction) -> Fraction:
    return phase_measure_fraction(theta, K, M, P) * normalized_growth_cube(theta, K, a)


def test_tradeoff_is_exact_for_rational_thresholds():
    K, M, P, a = Fraction(3, 2), Fraction(5), Fraction(2), Fraction(2, 3)
    for theta in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2),
                  Fraction(2, 3), Fraction(4, 5)):
        expected = theta * (1-theta) * K**2 * a / M
        assert tradeoff_product(theta, K, M, P, a) == expected


def test_half_threshold_uniquely_maximizes_balanced_product():
    K, M, P, a = Fraction(7, 4), Fraction(6), Fraction(2), Fraction(3, 5)
    optimum = tradeoff_product(Fraction(1, 2), K, M, P, a)
    for theta in (Fraction(1, 10), Fraction(1, 4), Fraction(2, 5),
                  Fraction(3, 5), Fraction(3, 4), Fraction(9, 10)):
        assert tradeoff_product(theta, K, M, P, a) < optimum
    assert optimum == K**2 * a / (4*M)


def test_phase_measure_and_growth_move_in_opposite_directions():
    K, M, P, a = Fraction(2), Fraction(5), Fraction(1), Fraction(1, 2)
    low, high = Fraction(1, 4), Fraction(3, 4)
    assert phase_measure_fraction(low, K, M, P) > phase_measure_fraction(high, K, M, P)
    assert normalized_growth_cube(low, K, a) < normalized_growth_cube(high, K, a)


def test_invalid_thresholds_and_incompatible_bounds_rejected():
    for theta in (Fraction(0), Fraction(1), Fraction(-1), Fraction(2)):
        try:
            phase_measure_fraction(theta, Fraction(1), Fraction(2), Fraction(1))
        except ValueError:
            pass
        else:
            raise AssertionError("invalid theta accepted")
    try:
        phase_measure_fraction(Fraction(1, 2), Fraction(3), Fraction(1), Fraction(2))
    except ValueError:
        pass
    else:
        raise AssertionError("incompatible M*P<K accepted")


if __name__ == "__main__":
    tests = [
        test_tradeoff_is_exact_for_rational_thresholds,
        test_half_threshold_uniquely_maximizes_balanced_product,
        test_phase_measure_and_growth_move_in_opposite_directions,
        test_invalid_thresholds_and_incompatible_bounds_rejected,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
