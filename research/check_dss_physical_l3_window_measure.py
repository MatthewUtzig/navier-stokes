#!/usr/bin/env python3
"""Exact-rational exponential lower enclosure for DSS physical-time windows."""
from fractions import Fraction


def _ceil_fraction(value: Fraction) -> int:
    return (value.numerator + value.denominator - 1) // value.denominator


def rational_exp_minus_lower(x_upper, oversample=10):
    """Return a rational lower bound for exp(-x) when 0 <= x <= x_upper.

    For m = oversample*ceil(x_upper), log(1-z) <= -z gives
    (1-x_upper/m)^m <= exp(-x_upper) <= exp(-x).
    """
    if isinstance(x_upper, (bool, float)):
        raise ValueError("x_upper must be an exact rational input")
    if isinstance(oversample, bool) or not isinstance(oversample, int) or oversample < 1:
        raise ValueError("oversample must be a positive integer")
    x_upper = Fraction(x_upper)
    if x_upper < 0:
        raise ValueError("x_upper must be nonnegative")
    if x_upper == 0:
        return Fraction(1)
    m = oversample * _ceil_fraction(x_upper)
    if m <= x_upper:
        raise AssertionError("internal enclosure scale must exceed x_upper")
    return (1 - x_upper / m) ** m


def physical_window_measure_lower(K, Cw, P, n):
    raw = (K, Cw, P)
    if any(isinstance(v, (bool, float)) for v in raw):
        raise ValueError("floats/booleans are not exact proof inputs")
    K, Cw, P = (Fraction(v) for v in raw)
    if min(K, Cw, P) <= 0 or isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("K,Cw,P and n must be positive")
    phase_lower = Fraction(21, 352) * K / Cw**3
    x_upper = (n + 1) * P
    return phase_lower * rational_exp_minus_lower(x_upper)


def main():
    K, Cw, P = Fraction(2), Fraction(1), Fraction(3, 4)
    phase_lower = Fraction(21, 176)
    for n in range(1, 101):
        x = (n + 1) * P
        m = 10 * _ceil_fraction(x)
        bound = physical_window_measure_lower(K, Cw, P, n)
        expected = phase_lower * (1 - x / m) ** m
        assert bound == expected
        assert bound > 0
        assert x / m <= Fraction(1, 10)
        # The old reciprocal expression is an upper bound, not a lower bound.
        assert phase_lower / (1 + x) > bound

    assert rational_exp_minus_lower(Fraction(0)) == 1
    for bad in (0, -1, True, 1.0):
        try:
            physical_window_measure_lower("1", "1", "1", bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid index accepted: {bad!r}")
    for bad in (True, 1.0, 0, -1):
        try:
            rational_exp_minus_lower(Fraction(1), bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid oversample accepted: {bad!r}")

    print("PASS: exact-rational exponential lower enclosure")
    print("PASS: positive duration floor for n=1..100")
    print("PASS: reversed 1/(1+x) inequality is not used as a lower bound")
    print("PASS: invalid indices and enclosure parameters rejected")
    print("NOTE: phase-set and stability hypotheses remain external")


if __name__ == "__main__":
    main()
