#!/usr/bin/env python3
"""Exact-rational checks for the finite DSS critical-tail patch certificate."""
from fractions import Fraction as F


def verify(a0: F, M: F, delta: F, sigma: F, period: F):
    """Return exact per-shell L3 lower bound, or raise ValueError."""
    if min(a0, delta, sigma, period) <= 0 or M < 0:
        raise ValueError("positive a0, delta, sigma, period and nonnegative M required")
    if 2 * delta >= period:
        raise ValueError("radial log-shells are not disjoint")
    if sigma > 1:
        raise ValueError("Taylor cap-area bound requires sigma <= 1")
    if M and M * M * (delta * delta + sigma * sigma) > a0 * a0 / 4:
        raise ValueError("Lipschitz patch does not certify |P| >= a0/2")

    # pi > 333/106 and 1-cos(sigma) >= sigma^2/2-sigma^4/24.
    # Integral on each shell: (a0/4)^3 * (2 delta) * cap_area_lower.
    shell_lower = (
        F(333, 3392) * a0**3 * delta * sigma**2
        * (1 - sigma**2 / 12)
    )
    assert shell_lower > 0
    return shell_lower


def test_valid_certificate():
    assert verify(F(1), F(2), F(1, 10), F(1, 5), F(1)) == F(333, 3392) * F(1, 10) * F(1, 25) * (1 - F(1, 300))


def test_zero_lipschitz():
    assert verify(F(1, 2), F(0), F(1, 10), F(1, 5), F(1)) > 0


def test_reject_overlapping_shells():
    try:
        verify(F(1), F(1), F(1, 2), F(1, 5), F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("overlapping shells accepted")


def test_reject_bad_patch_radius():
    try:
        verify(F(1, 10), F(1), F(1, 5), F(1, 5), F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("invalid Lipschitz patch accepted")


def test_reject_large_spherical_radius():
    try:
        verify(F(1), F(0), F(1, 10), F(11, 10), F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("sigma > 1 accepted")


if __name__ == "__main__":
    tests = [test_valid_certificate, test_zero_lipschitz,
             test_reject_overlapping_shells, test_reject_bad_patch_radius,
             test_reject_large_spherical_radius]
    for test in tests:
        test()
    print(f"{len(tests)}/{len(tests)} exact-rational tests passed")
