#!/usr/bin/env python3
"""Exact-rational checks for the time-endpoint DSS Serrin corollary.

Checks exponent algebra only. It does not verify a profile tail, local tracking,
or any Navier-Stokes PDE hypothesis.
"""
from fractions import Fraction as F


def alpha(p: F) -> F:
    """Physical Lp scaling exponent; p must be finite and positive."""
    if p <= 0:
        raise ValueError("p must be positive")
    return -F(1, 2) + F(3, 2) / p


def critical_q(p: F) -> F:
    if p <= 3:
        raise ValueError("the finite Serrin ray requires p > 3")
    return 2 * p / (p - 3)


def interpolation_theta(q0: F) -> F:
    if q0 < 3:
        raise ValueError("the local interpolation bridge requires q0 >= 3")
    return 3 * (q0 - 3) / (4 * q0 - 6)


def check_interpolation_threshold() -> int:
    checked = 0
    assert interpolation_theta(F(3)) == 0
    for q0 in (F(31, 10), F(7, 2), F(4), F(6), F(8), F(20)):
        theta = interpolation_theta(q0)
        balance_k = -F(3, 1) / (4 * q0 - 6)
        assert theta > 0
        assert F(3, 4) + F(3, 2) * balance_k == theta
        assert (3 - q0) * balance_k == theta
        checked += 1
    return checked


def check_finite_p_region() -> int:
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
        # q=infinity is admissible for p>3 and has a growing lower bound.
        assert -a > 0
        checked += 1
        for factor in (F(1), F(5, 4), F(2), F(3)):
            q = factor * qc
            assert 2 / q + 3 / p <= 1
            assert q * a + 1 <= 0
            checked += 1
    return checked


def check_infinite_spatial_exponent() -> int:
    a = -F(1, 2)
    checked = 0
    assert a < 0
    for q in (F(2), F(3), F(4), F(8), F(16)):
        assert 2 / q <= 1
        assert 1 + q * a <= 0
        checked += 1
    # q=infinity follows from the same negative spatial scaling exponent.
    assert -a > 0
    return checked + 1


def check_p3_endpoint_boundary() -> int:
    # At p=3 the similarity scaling is invariant, so fixed-radius mass
    # alone cannot make the L-infinity-in-time norm diverge.
    assert alpha(F(3)) == 0
    # The non-L3 tail plus tracking on every fixed radius is a separate
    # analytic hypothesis, not an exponent identity.
    return 1


def main() -> None:
    counts = (
        check_interpolation_threshold()
        + check_finite_p_region()
        + check_infinite_spatial_exponent()
        + check_p3_endpoint_boundary()
    )
    print(
        "PASS: exact Fraction checks for "
        f"{counts} interpolation/Serrin endpoint cases; "
        "p=3 correctly requires an additional non-L3 profile-tail hypothesis."
    )


if __name__ == "__main__":
    main()
