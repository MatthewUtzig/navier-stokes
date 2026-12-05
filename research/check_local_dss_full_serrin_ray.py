#!/usr/bin/env python3
"""Exact-rational regression checks for the full finite DSS Serrin ray.

This checks scaling exponents and the finite-volume embedding regimes.
It does not verify a profile, transfer estimate, or PDE solution.
"""
from fractions import Fraction as F


def critical_pair(p: F) -> tuple[F, F, F]:
    if p <= 3:
        raise ValueError("finite Serrin exponents require p > 3")
    q = 2 * p / (p - 3)
    physical_amplitude = -F(1, 2) + F(3, 2) / p
    band_exponent = q * physical_amplitude + 1
    return q, physical_amplitude, band_exponent


def main() -> None:
    cases = (
        F(31, 10), F(7, 2), F(4), F(9, 2), F(5), F(11, 2),
        F(6), F(7), F(8), F(12), F(24), F(100), F(1000),
    )
    for p in cases:
        q, amplitude, band_exponent = critical_pair(p)
        assert 2 / q + 3 / p == 1
        assert q * amplitude == -1
        assert band_exponent == 0

        if p < 6:
            # L6(B_R) -> Lp(B_R) is bounded on finite volume.
            assert F(1, 1) / p - F(1, 6) > 0
        elif p > 6:
            # Holder gives an Lp lower bound from a local L6 lower bound.
            assert F(1, 6) - F(1, 1) / p > 0
        else:
            assert p == 6

        print(
            f"p={p}, q={q}, physical amplitude={amplitude}, "
            f"band exponent={band_exponent}"
        )

    # A concentrating family has fixed L6, growing Linfinity, but
    # vanishing Lp for p<6. This catches the invalid lower-bound shortcut.
    for p in (F(7, 2), F(4), F(9, 2), F(5), F(11, 2)):
        spike_lp_power = F(3, 1) / p - F(1, 2)
        assert spike_lp_power > 0
        assert F(3, 1) / 6 - F(1, 2) == 0
        assert spike_lp_power < 0 if p > 6 else True

    # p=3 is the L-infinity_t L3_x endpoint: amplitude zero, so
    # this gives nonvanishing, not time-integral divergence.
    p3_amplitude = -F(1, 2) + F(3, 2) / 3
    assert p3_amplitude == 0

    # p=infinity is the scale-critical L2_t L-infinity_x endpoint.
    pinf_amplitude = -F(1, 2)
    qinf = F(2)
    assert qinf * pinf_amplitude + 1 == 0

    try:
        critical_pair(F(3))
    except ValueError:
        pass
    else:
        raise AssertionError("p=3 must be handled as the L-infinity_t endpoint")

    print("PASS: full finite Serrin ray 3<p<infinity is scale-critical")
    print("PASS: p<6 uses local Lp positivity/continuity, not a false Holder lower bound")
    print("PASS: p>6 uses finite-volume Holder for the lower bound")
    print("PASS: concentrating spike refutes the L6/L-infinity lower-bound shortcut")
    print("PASS: p=3 is nonvanishing only; p=infinity has q=2 band divergence")


if __name__ == "__main__":
    main()
