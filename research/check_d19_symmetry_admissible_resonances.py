#!/usr/bin/env python3
"""Exact-integer checks for D19 symmetry-admissible multiplier resonances."""


def check():
    for M in range(20, 10000):
        m = 38
        pressure_l = 2 * M - 1
        toroidal_l = 2 * M - 2
        assert m <= pressure_l
        assert m <= toroidal_l
        assert 0 == (m // 19) % 2  # screw parity: n=0, m/19 even
        pressure = pressure_l * (pressure_l + 1) - 4 * M * M + 2 * M
        toroidal = 4 * M * M - 6 * M + 2 - toroidal_l * (toroidal_l + 1)
        assert pressure == 0
        assert toroidal == 0
    # The identities hold symbolically by coefficient expansion:
    # (2M-1)(2M) - 4M^2 + 2M == 0
    # 4M^2-6M+2 - (2M-2)(2M-1) == 0
    print("PASS: 9,980 integer orders admit m=38 pressure and toroidal roots")
    print("PASS: both multiplier identities vanish exactly")
    print("LIMIT: harmonic transformation laws and recurrence multipliers are external hypotheses")


if __name__ == "__main__":
    check()
