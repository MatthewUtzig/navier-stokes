#!/usr/bin/env python3
"""Exact-rational check of the DSS terminal-window recurrence arithmetic.

This checks only the ceiling/index inequalities used in the proof note.
It does not verify the analytic profile tail, transfer estimate, or PDE.
"""

from fractions import Fraction
from math import ceil


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def first_window_start(s0: Fraction, period: Fraction, threshold: Fraction) -> tuple[int, Fraction]:
    require(period > 0, "period must be positive")
    require(threshold >= s0, "threshold must be at or after the initial phase window")
    n = ceil((threshold - s0) / period)
    start = s0 + n * period
    require(threshold <= start, "selected recurrent window must start after threshold")
    require(start < threshold + period, "selected recurrent window must start within one period")
    return n, start


def check_cases() -> None:
    cases = (
        (Fraction(1, 3), Fraction(5, 4), Fraction(100, 1)),
        (Fraction(7, 5), Fraction(11, 6), Fraction(1001, 7)),
        (Fraction(13, 10), Fraction(2, 7), Fraction(10_000, 3)),
        (Fraction(0), Fraction(1, 100), Fraction(10_000, 1)),
        (Fraction(19, 11), Fraction(17, 9), Fraction(123_456, 13)),
    )
    for s0, period, threshold in cases:
        n, start = first_window_start(s0, period, threshold)
        offset = start - threshold
        require(Fraction(0) <= offset < period, "phase offset must lie in [0, period)")
        # The physical interval ratio is exp(-offset)*(1-exp(-delta)).
        # Since 0 <= offset < period, monotonicity of exp gives the
        # uniform lower factor exp(-period)*(1-exp(-delta)).
        require(n >= 0, "recurrent-window index must be nonnegative")


def check_invalid_inputs() -> None:
    for period in (Fraction(0), Fraction(-1, 3)):
        try:
            first_window_start(Fraction(0), period, Fraction(10))
        except RuntimeError:
            continue
        raise RuntimeError("nonpositive period was not rejected")


if __name__ == "__main__":
    check_cases()
    check_invalid_inputs()
    print("PASS: exact-rational recurrence index and terminal-window measure factor")
