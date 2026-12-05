#!/usr/bin/env python3
"""Exact rational check of half-period anti-symmetry cancellation."""
from fractions import Fraction as Q


def main():
    # Four equal subinterval samples on a period T=1. Values are nonzero
    # pointwise but pair with their negatives after a half-period shift.
    values = (Q(3, 2), Q(-1, 3), Q(-3, 2), Q(1, 3))
    half = len(values) // 2
    assert all(values[(i + half) % len(values)] == -values[i]
               for i in range(len(values)))
    average = sum(values, Q(0)) / len(values)
    assert average == 0
    assert any(v != 0 for v in values)
    print("PASS: nonzero pointwise samples have exact zero period average")
    print("SCOPE: finite sample regression for the temporal anti-symmetry lemma only")


if __name__ == "__main__":
    main()
