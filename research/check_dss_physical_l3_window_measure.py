#!/usr/bin/env python3
"""Exact-rational physical-time measure lower bound for DSS L3 windows."""
from fractions import Fraction


def physical_window_measure_lower(K, Cw, P, n):
    raw = (K, Cw, P)
    if any(isinstance(v, (bool, float)) for v in raw):
        raise ValueError("floats/booleans are not exact proof inputs")
    K, Cw, P = (Fraction(v) for v in raw)
    if min(K, Cw, P) <= 0 or isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("K,Cw,P and n must be positive")
    phase_lower = Fraction(21, 352) * K / Cw**3
    return phase_lower / (1 + (n + 1) * P)


def main():
    for n in range(1, 101):
        bound = physical_window_measure_lower("2", "1", "3/4", n)
        expected = Fraction(21, 176) / (1 + Fraction(3, 4) * (n + 1))
        assert bound == expected
        assert bound > 0
    assert physical_window_measure_lower("2", "1", "3/4", 1) == Fraction(21, 440)
    print("PASS: exact rational physical-time measure floor")
    print("PASS: positivity for n=1..100")
    print("PASS: 1/n conservative window-duration scaling")
    for bad in (0, -1, True, 1.0):
        try:
            physical_window_measure_lower("1", "1", "1", bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid index accepted: {bad!r}")
    print("PASS: invalid indices rejected")


if __name__ == "__main__":
    main()
