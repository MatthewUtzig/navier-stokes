#!/usr/bin/env python3
"""Exact-rational regression for the log-periodic sphere-average identity."""
from fractions import Fraction as Q


def periodic_piecewise_integral(x, period, intervals):
    """Integrate a periodic piecewise-constant function over [x, x+period]."""
    total = Q(0)
    end = x + period
    cursor = x
    base_period = period
    while cursor < end:
        local = cursor % base_period
        remaining = min(end - cursor, base_period - local)
        for left, right, value in intervals:
            overlap = max(Q(0), min(local + remaining, right) - max(local, left))
            total += overlap * value
        cursor += remaining
    return total


def check_case(period, intervals, shifts):
    base = periodic_piecewise_integral(Q(0), period, intervals)
    for shift in shifts:
        shifted = periodic_piecewise_integral(shift, period, intervals)
        assert shifted == base


def main():
    half_period = Q(1)
    intervals = (
        (Q(0), Q(1, 4), Q(2)),
        (Q(1, 4), Q(3, 4), Q(5)),
        (Q(3, 4), Q(1), Q(3)),
    )
    check_case(
        half_period,
        intervals,
        (Q(0), Q(1, 8), Q(1, 3), Q(1, 2), Q(7, 8), Q(5, 3)),
    )
    print("PASS: exact-rational log-periodic one-cell average identity")


if __name__ == "__main__":
    main()
