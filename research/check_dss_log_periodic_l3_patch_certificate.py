#!/usr/bin/env python3
"""Exact-rational checks for the log-periodic critical-L3 patch certificate."""
from fractions import Fraction as Q
from math import floor


def patch_count(log_span: Q, period: Q, half_width: Q) -> int:
    assert period > 0 and 0 < 2 * half_width < period
    return max(0, floor((log_span - 2 * half_width) / period))


def actual_complete_windows(log_span: Q, period: Q, half_width: Q, offset: Q) -> int:
    """Count lattice-centered windows wholly inside [0, log_span]."""
    lo = (half_width - offset) / period
    hi = (log_span - half_width - offset) / period
    first = -floor(-lo)  # exact ceil(lo)
    last = floor(hi)
    return max(0, last - first + 1)


def l3_cubed_lower_bound(a0: Q, delta: Q, sigma: Q, n: int) -> Q:
    assert a0 > 0 and 0 < sigma <= 1 and delta > 0 and n >= 0
    # pi is factored out; cap area >= pi*sigma^2*(1-sigma^2/12).
    return Q(n) * a0**3 * delta * sigma**2 * (1 - sigma**2 / 12) / 32


def main() -> None:
    a0, M = Q(3, 2), Q(2)
    delta, sigma = Q(1, 8), Q(1, 4)
    assert M**2 * (delta**2 + sigma**2) <= a0**2 / 4
    assert a0 / 2 - a0 / 4 == a0 / 4

    period = Q(2)
    tested_offsets = 0
    for span in (Q(1), Q(5), Q(20), Q(100)):
        lower = patch_count(span, period, delta)
        for j in range(100):
            offset = period * Q(j, 100)
            assert actual_complete_windows(span, period, delta, offset) >= lower
            tested_offsets += 1
    assert patch_count(Q(100), period, delta) > patch_count(Q(20), period, delta)

    assert 2 * delta == Q(1, 4)
    for sig in (Q(1, 10), Q(1, 2), Q(1)):
        assert sig**2 * (1 - sig**2 / 12) > 0

    c1 = l3_cubed_lower_bound(a0, delta, sigma, 1)
    c7 = l3_cubed_lower_bound(a0, delta, sigma, 7)
    assert c1 > 0 and c7 == 7 * c1

    print("log-periodic critical-L3 patch certificate: exact-rational checks passed")
    print(f"lattice-offset checks: {tested_offsets}")
    print(f"one-window lower bound = pi * {c1}")
    print(f"seven-window lower bound = pi * {c7}")


if __name__ == "__main__":
    main()
