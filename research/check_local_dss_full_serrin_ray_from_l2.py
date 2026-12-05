#!/usr/bin/env python3
"""Exact-rational checks for the local-L2 DSS full Serrin-ray corollary.

The PDE hypotheses and local interpolation theorem are documented in
LOCAL_DSS_FULL_SERRIN_RAY_FROM_L2.md and DSS_L3_LOCAL_INTERPOLATION_BRIDGE.md.
This checker verifies only the interpolation exponent and scaling algebra.
"""
from fractions import Fraction as F


def alpha(p: F) -> F:
    """Power of tau in the local L^p lower bound."""
    return -F(1, 2) + F(3, 2) / p


def critical_q(p: F) -> F:
    if p <= 3:
        raise ValueError("the finite Serrin ray requires p > 3")
    return 2 * p / (p - 3)


def interpolation_theta(q0: F) -> F:
    """Decay exponent in the local L2/H1-to-L3 interpolation bridge."""
    if q0 < 3:
        raise ValueError("the local interpolation bridge requires q0 >= 3")
    return 3 * (q0 - 3) / (4 * q0 - 6)


def check_interpolation_threshold() -> int:
    checked = 0
    assert interpolation_theta(F(3)) == 0
    assert interpolation_theta(F(4)) == F(3, 10)
    for q0 in (F(31, 10), F(7, 2), F(4), F(6), F(8), F(20)):
        assert interpolation_theta(q0) > 0
        checked += 1
    # The exact denominator is positive throughout the admissible range.
    for q0 in (F(3), F(31, 10), F(4), F(20)):
        assert 4 * q0 - 6 > 0
        checked += 1
    return checked


def check_finite_p() -> int:
    checked = 0
    samples = (
        F(31, 10), F(7, 2), F(4), F(9, 2), F(5),
        F(59, 10), F(6), F(8), F(12), F(30),
    )
    for p in samples:
        a = alpha(p)
        qc = critical_q(p)
        assert a < 0
        assert qc * a == -1
        for factor in (F(1), F(5, 4), F(2), F(3)):
            q = factor * qc
            assert 2 / q + 3 / p <= 1
            assert q * a <= -1
            assert q * a + 1 <= 0
            checked += 1
        checked += 1
    return checked


def check_infinite_p() -> int:
    a = -F(1, 2)
    q = F(2)
    assert q * a == -1
    assert 2 / q == 1
    return 2


def check_endpoint_p3() -> None:
    # Local L2 tracking gives only a positive lower bound at p=3.
    assert alpha(F(3)) == 0


def main() -> None:
    interpolation_count = check_interpolation_threshold()
    finite_count = check_finite_p()
    infinite_count = check_infinite_p()
    check_endpoint_p3()
    print(
        "PASS: exact Fraction checks for "
        f"{interpolation_count + finite_count + infinite_count} interpolation/scaling cases; "
        "p=3 endpoint correctly left open."
    )


if __name__ == "__main__":
    main()
