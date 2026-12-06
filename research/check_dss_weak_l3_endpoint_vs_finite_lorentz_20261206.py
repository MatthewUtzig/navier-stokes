#!/usr/bin/env python3
"""Exact rational regression checks for finite-q/weak-L3 shell distinction."""
from fractions import Fraction


def finite_q_shell_coefficient(q: int, rho: Fraction) -> Fraction:
    """Closed-form lower coefficient for a positive integer q regression case."""
    if type(q) is not int or q <= 0:
        raise ValueError("q must be a positive integer in this exact checker")
    if not (0 < rho < 1):
        raise ValueError("rho must lie strictly between zero and one")
    return min(Fraction(1), Fraction(3, q)) * (1 - rho)


def finite_q_lower_bound(shells: int, c: Fraction, q: int, rho: Fraction) -> Fraction:
    if type(shells) is not int or shells < 1:
        raise ValueError("shells must be a positive integer")
    if c <= 0:
        raise ValueError("c must be positive")
    return shells * c**q * finite_q_shell_coefficient(q, rho)


def weak_l3_lower_bound(c: Fraction, shells: int) -> Fraction:
    if c <= 0 or type(shells) is not int or shells < 1:
        raise ValueError("require c>0 and a positive integer shell count")
    # The supremum sees one shell; it does not sum shell contributions.
    return c


def test_finite_q_accumulates_linearly():
    rho, c = Fraction(3, 4), Fraction(2)
    for q in (1, 2, 3, 6, 12, 100):
        one = finite_q_lower_bound(1, c, q, rho)
        many = finite_q_lower_bound(17, c, q, rho)
        assert many == 17 * one
        assert one > 0


def test_weak_l3_lower_bound_is_independent_of_shell_count():
    c = Fraction(7, 5)
    assert [weak_l3_lower_bound(c, n) for n in (1, 2, 17, 10_000)] == [c] * 4


def test_endpoint_distinction_at_q_three():
    rho, c = Fraction(9, 10), Fraction(3, 2)
    assert finite_q_lower_bound(20, c, 3, rho) == 20 * c**3 * (1-rho)
    assert weak_l3_lower_bound(c, 20) == c


def test_near_one_gap_remains_positive_exactly():
    rho = Fraction(999_999, 1_000_000)
    assert finite_q_shell_coefficient(1, rho) > 0
    assert finite_q_shell_coefficient(1000, rho) > 0


def test_invalid_inputs_rejected():
    for q, rho in ((0, Fraction(1, 2)), (-1, Fraction(1, 2)),
                   (1, Fraction(0)), (1, Fraction(1))):
        try:
            finite_q_shell_coefficient(q, rho)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid q/rho accepted")
    for n in (0, -1, True):
        try:
            finite_q_lower_bound(n, Fraction(1), 1, Fraction(1, 2))
        except ValueError:
            pass
        else:
            raise AssertionError("invalid shell count accepted")


if __name__ == "__main__":
    tests = [
        test_finite_q_accumulates_linearly,
        test_weak_l3_lower_bound_is_independent_of_shell_count,
        test_endpoint_distinction_at_q_three,
        test_near_one_gap_remains_positive_exactly,
        test_invalid_inputs_rejected,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
