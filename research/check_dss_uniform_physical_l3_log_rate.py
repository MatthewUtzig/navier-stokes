#!/usr/bin/env python3
"""Exact-rational checker for the growing-radius DSS physical L3 transfer."""

from __future__ import annotations

from fractions import Fraction
from math import ceil


def _fraction(value: Fraction | int | str) -> Fraction:
    return value if isinstance(value, Fraction) else Fraction(value)


def critical_l3_scaling_exponent() -> Fraction:
    """Exponent of tau in ||tau^-1/2 U(x/sqrt(tau))||_3."""
    return Fraction(-1, 2) + Fraction(3, 2 * 3)


def local_holder_radius_exponent() -> Fraction:
    """Exponent of R in ||f||_{L3(B_R)} <= |B_R|^(1/6)||f||_6."""
    return 3 * (Fraction(1, 3) - Fraction(1, 6))


def error_decay_exponent(stability_rate: Fraction, radius_rate: Fraction) -> Fraction:
    """Positive beta means R(s)^(1/2) exp(-lambda*s) still decays."""
    lam = _fraction(stability_rate)
    eta = _fraction(radius_rate)
    return lam - eta / 2


def _validated_rates(
    stability_rate_lower: Fraction,
    radius_rate: Fraction | None,
) -> tuple[Fraction, Fraction]:
    lam = _fraction(stability_rate_lower)
    eta = lam if radius_rate is None else _fraction(radius_rate)
    beta = error_decay_exponent(lam, eta)
    if lam <= 0 or eta <= 0 or beta <= 0:
        raise ValueError("require lambda > 0 and 0 < eta < 2*lambda")
    return eta, beta


def sufficient_onset_holds(
    n: int,
    error_constant_upper: Fraction,
    profile_log_coefficient_lower: Fraction,
    stability_rate_lower: Fraction,
    radius_rate: Fraction | None = None,
) -> bool:
    if n <= 0:
        return False
    a = _fraction(error_constant_upper)
    c = _fraction(profile_log_coefficient_lower)
    if a < 0 or c <= 0:
        raise ValueError("invalid one-sided enclosure")
    eta, beta = _validated_rates(stability_rate_lower, radius_rate)
    s = Fraction(n)
    return 8 * a**3 <= c * eta * s * (1 + 3 * beta * s)


def minimal_onset(
    error_constant_upper: Fraction,
    profile_log_coefficient_lower: Fraction,
    stability_rate_lower: Fraction,
    stability_start_upper: Fraction = Fraction(1),
    radius_rate: Fraction | None = None,
) -> int:
    """Find first integer n >= ceil(s0) satisfying the rational gate."""
    a = _fraction(error_constant_upper)
    c = _fraction(profile_log_coefficient_lower)
    s0 = _fraction(stability_start_upper)
    if a < 0 or c <= 0:
        raise ValueError("invalid one-sided enclosure")
    if s0 < 0:
        raise ValueError("stability start must be nonnegative")
    eta, beta = _validated_rates(stability_rate_lower, radius_rate)

    lo = max(1, ceil(s0))
    hi = lo

    def holds(n: int) -> bool:
        s = Fraction(n)
        return 8 * a**3 <= c * eta * s * (1 + 3 * beta * s)

    while not holds(hi):
        hi *= 2

    while lo < hi:
        mid = (lo + hi) // 2
        if holds(mid):
            hi = mid
        else:
            lo = mid + 1

    if lo > max(1, ceil(s0)) and holds(lo - 1):
        raise AssertionError("binary search did not return the minimal onset")
    return lo


def sample_checks() -> None:
    assert critical_l3_scaling_exponent() == 0
    assert local_holder_radius_exponent() == Fraction(1, 2)

    for lam in (Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(3, 2)):
        eta = lam
        beta = error_decay_exponent(lam, eta)
        assert beta == lam / 2
        assert beta > 0

    # Exact boundary example: n=2 is the first integer satisfying
    # 8 <= n * (1 + 3n/2), while n=1 fails.
    assert not sufficient_onset_holds(1, Fraction(1), Fraction(1), Fraction(1))
    assert sufficient_onset_holds(2, Fraction(1), Fraction(1), Fraction(1))
    assert minimal_onset(Fraction(1), Fraction(1), Fraction(1), Fraction(1)) == 2

    # Moving eta closer to 2*lambda improves the leading coefficient
    # (c*eta/8) but requires a later onset because the error decays slower.
    eta = Fraction(3, 2)
    assert error_decay_exponent(Fraction(1), eta) == Fraction(1, 4)
    assert minimal_onset(
        Fraction(1), Fraction(1), Fraction(1), Fraction(1), radius_rate=eta
    ) == 3

    base = minimal_onset(Fraction(3), Fraction(1, 2), Fraction(1, 4), Fraction(2))
    stronger_profile = minimal_onset(Fraction(3), Fraction(1), Fraction(1, 4), Fraction(2))
    faster_stability = minimal_onset(Fraction(3), Fraction(1, 2), Fraction(1, 2), Fraction(2))
    smaller_error = minimal_onset(Fraction(2), Fraction(1, 2), Fraction(1, 4), Fraction(2))
    assert stronger_profile <= base
    assert faster_stability <= base
    assert smaller_error <= base

    print("PASS: exact critical-L3 scaling, growing-radius balance, and rational onset")


if __name__ == "__main__":
    sample_checks()
