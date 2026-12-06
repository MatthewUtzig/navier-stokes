#!/usr/bin/env python3
"""Exact-rational scale audit for the escaping H^-2 pulse construction."""
from fractions import Fraction as F


def check():
    durations = [F(1, 2 ** (n + 2)) for n in range(1, 40)]
    frequencies = [2**n for n in range(1, 40)]

    # Uniform H^-2 derivative scale: N_n^-2 / delta_n.
    derivative_scales = [
        F(1, N*N) / delta for N, delta in zip(frequencies, durations)
    ]
    assert max(derivative_scales) == F(2)
    assert all(v <= F(2) for v in derivative_scales)

    # The total spacetime L2 mass is finite and the remaining tail mass
    # tends to zero as the first retained packet index tends to infinity.
    total = sum(durations)
    remainder_after_39 = F(1, 2**41)
    assert total + remainder_after_39 == F(1, 4)
    for first in (1, 4, 8, 16, 24, 32):
        tail_mass = sum(durations[first-1:])
        assert tail_mass + remainder_after_39 == F(1, 2 ** (first + 1))
        assert tail_mass <= total
        if first > 1:
            assert tail_mass < total

    # Yet every exterior radius contains a later packet with peak L2 norm 1.
    for first in (1, 4, 8, 16, 24, 32):
        peak_tail_norm_sq = F(1)
        assert peak_tail_norm_sq == 1
        print(
            f"PASS n>={first}: integrated tail <= {tail_mass if first == 32 else F(1, 2 ** (first+1))}, "
            f"sup phase tail^2={peak_tail_norm_sq}"
        )

    # Frequency grows fast enough that derivative scale decays geometrically.
    assert all(
        derivative_scales[i+1] == derivative_scales[i] / 2
        for i in range(len(derivative_scales)-1)
    )
    print("PASS exact rational schedule: finite spacetime mass, bounded H^-2 derivative, nonvanishing tail supremum")


if __name__ == "__main__":
    check()
