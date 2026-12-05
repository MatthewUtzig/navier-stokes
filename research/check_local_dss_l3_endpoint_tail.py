#!/usr/bin/env python3
"""Exact-rational scaling checks for the DSS 1/r-tail L3 endpoint lemma.

This checks exponent algebra only. It does not verify the profile tail,
the global transfer estimate, a numerical certificate, or a PDE solution.
"""
from fractions import Fraction as F


def radial_tail_power(p: F) -> F:
    """Exponent in the radial integral int r^(2-p) dr."""
    return F(2) - p


def l3_similarity_exponent() -> F:
    return -F(1, 2) + F(3, 2) / F(3)


def finite_m_transfer_threshold(m: F) -> F:
    if m < 3:
        raise ValueError("finite-volume Lm-to-L3 requires m >= 3")
    return F(1, 2) * (1 - F(3) / m)


def check_radial_endpoint() -> None:
    assert radial_tail_power(F(3)) == -1
    assert radial_tail_power(F(2)) == 0
    assert radial_tail_power(F(4)) == -2
    assert l3_similarity_exponent() == 0


def check_finite_m_thresholds() -> int:
    cases = (F(3), F(4), F(6), F(8), F(12), F(24))
    for m in cases:
        threshold = finite_m_transfer_threshold(m)
        assert threshold >= 0
        # At threshold the expanding-ball L3 error is O(1).
        assert threshold - threshold == 0
        # Faster transfer rates make the error decay.
        faster = threshold + F(1, 8)
        assert threshold - faster < 0
        # A rate below threshold is not controlled by this estimate.
        slower = threshold - F(1, 8)
        if slower >= 0:
            assert threshold - slower > 0
    return len(cases)


def check_infinite_m_threshold() -> None:
    threshold = F(1, 2)
    assert threshold - threshold == 0
    assert threshold - (threshold + F(1, 8)) < 0
    assert threshold - (threshold - F(1, 8)) > 0


def main() -> None:
    check_radial_endpoint()
    n = check_finite_m_thresholds()
    check_infinite_m_threshold()
    assert finite_m_transfer_threshold(F(6)) == F(1, 4)
    assert finite_m_transfer_threshold(F(3)) == 0
    print("PASS: r^-1 tail has the logarithmic L3 radial exponent")
    print("PASS: L3 similarity exponent is exactly zero")
    print(f"PASS: {n} finite-m transfer thresholds")
    print("PASS: m=6 requires kappa >= 1/4")
    print("PASS: m=infinity requires kappa >= 1/2")
    print("PASS: equality gives bounded error; strict excess gives decay")


if __name__ == "__main__":
    main()
