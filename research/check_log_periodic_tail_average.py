#!/usr/bin/env python3
"""Exact-rational regression for the log-periodic moving-average identity.

This checks only the scalar averaging step. It does not verify the
Navier--Stokes profile equation or the bounded-residual hypothesis.
"""

from fractions import Fraction as Q


PERIOD = Q(1)
SEGMENTS = [
    (Q(0), Q(1, 4), Q(1)),
    (Q(1, 4), Q(1, 2), Q(3)),
    (Q(1, 2), Q(3, 4), Q(-2)),
    (Q(3, 4), Q(1), Q(4)),
]


def integrate_one_period_from(start):
    """Integrate a period-one piecewise-constant function over [start,start+1]."""
    x = start % PERIOD
    remaining = PERIOD
    total = Q(0)

    while remaining:
        for left, right, value in SEGMENTS:
            if left <= x < right:
                step = min(right - x, remaining)
                total += value * step
                remaining -= step
                x = (x + step) % PERIOD
                break
        else:
            raise AssertionError(f"no segment contains phase {x}")

    return total


def main():
    expected = sum(
        (value * (right - left) for left, right, value in SEGMENTS),
        Q(0),
    )
    assert expected == Q(3, 2)

    phases = [
        Q(-17, 13),
        Q(0),
        Q(1, 17),
        Q(1, 4),
        Q(3, 8),
        Q(7, 11),
        Q(19, 7),
        Q(103, 29),
    ]
    for phase in phases:
        actual = integrate_one_period_from(phase)
        assert actual == expected, (phase, actual, expected)

    print(f"PASS: one-period average is phase-independent and equals {expected}.")
    print("PASS: the sample nonconstant periodic component averages to zero over one full period.")


if __name__ == "__main__":
    main()
