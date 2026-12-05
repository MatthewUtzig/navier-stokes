#!/usr/bin/env python3
"""Exact-rational checks for the DSS critical-L3 distribution-tail corollary.

This checker verifies constants, exponents, radius selection, and one rational
lower enclosure. It does not verify the profile, PDE, certificate, or stability.
"""
from fractions import Fraction as F

from check_dss_physical_l3_window_measure import rational_exp_minus_lower


def _exact_positive(value, name):
    if isinstance(value, (bool, float)):
        raise ValueError(f"{name} must be an exact rational input")
    value = F(value)
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    return value


def radius_log_ratio(K, P, level):
    K = _exact_positive(K, "K")
    P = _exact_positive(P, "P")
    level = _exact_positive(level, "level")
    return F(32) * P * level**3 / K


def profile_threshold_cubed(K, P, log_radius_ratio):
    K = _exact_positive(K, "K")
    P = _exact_positive(P, "P")
    log_radius_ratio = _exact_positive(log_radius_ratio, "log radius ratio")
    return K * log_radius_ratio / (4 * P)


def orlicz_threshold(P, K, kappa):
    P = _exact_positive(P, "P")
    K = _exact_positive(K, "K")
    kappa = _exact_positive(kappa, "kappa")
    return F(16) * P / (K * kappa)


def layer_cake_power(kappa):
    kappa = _exact_positive(kappa, "kappa")
    return F(2) + 1 / kappa


def theta_forces_divergence(theta, threshold):
    if isinstance(theta, (bool, float)) or isinstance(threshold, (bool, float)):
        raise ValueError("theta and threshold must be exact rationals")
    theta, threshold = F(theta), F(threshold)
    if theta <= 0 or threshold <= 0:
        raise ValueError("theta and threshold must be positive")
    return theta >= threshold


def rational_distribution_lower(T, delta, P, K, kappa, C0, Rstar, level):
    """Conservative rational lower enclosure for the tail-measure formula.

    This helper requires integral 1/kappa and 1/(2*kappa) so all algebraic
    powers remain rational. The exponential factor is outward-bounded below.
    """
    T = _exact_positive(T, "T")
    delta = _exact_positive(delta, "delta")
    P = _exact_positive(P, "P")
    K = _exact_positive(K, "K")
    kappa = _exact_positive(kappa, "kappa")
    C0 = _exact_positive(C0, "C0")
    Rstar = _exact_positive(Rstar, "Rstar")
    level = _exact_positive(level, "level")
    if delta > P:
        raise ValueError("phase-set measure delta cannot exceed period P")
    inv_kappa = 1 / kappa
    inv_2kappa = 1 / (2 * kappa)
    if inv_kappa.denominator != 1 or inv_2kappa.denominator != 1:
        raise ValueError("sample enclosure requires integral reciprocal powers of kappa")
    threshold = orlicz_threshold(P, K, kappa)
    exponent = P + threshold * level**3
    exp_lower = rational_exp_minus_lower(exponent)
    algebraic = T * delta * (level / C0) ** int(inv_kappa)
    algebraic *= Rstar ** (-int(inv_2kappa))
    return algebraic * exp_lower


def main():
    P = F(1, 8)
    K = F(2)
    kappa = F(1, 2)
    level = F(1)
    log_ratio = radius_log_ratio(K, P, level)
    assert log_ratio == 2
    assert profile_threshold_cubed(K, P, log_ratio) == 8
    assert profile_threshold_cubed(K, P, log_ratio) == 8 * level**3

    threshold = orlicz_threshold(P, K, kappa)
    assert threshold == 2
    assert layer_cake_power(kappa) == 4
    assert theta_forces_divergence(threshold, threshold)
    assert theta_forces_divergence(threshold + F(1, 10), threshold)
    assert not theta_forces_divergence(threshold - F(1, 10), threshold)

    # Synthetic exact-rational sample. This is an enclosure for the derived
    # lower-tail expression, not a numerical PDE or profile certificate.
    lower = rational_distribution_lower(
        T=1, delta=F(1, 16), P=P, K=K, kappa=kappa,
        C0=1, Rstar=1, level=level,
    )
    assert lower > 0
    assert lower <= F(1, 16)

    try:
        rational_distribution_lower(
            T=1, delta=F(1, 4), P=P, K=K, kappa=kappa,
            C0=1, Rstar=1, level=level,
        )
    except ValueError:
        pass
    else:
        raise AssertionError("phase-set measure larger than one period accepted")

    # The endpoint layer-cake integrand has positive polynomial power.
    assert layer_cake_power(kappa) > -1
    for bad in (True, 1.0, 0, -1):
        try:
            radius_log_ratio(K, P, bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid level accepted: {bad!r}")
    for bad in (True, 1.0, 0, -1):
        try:
            orlicz_threshold(P, K, bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid kappa accepted: {bad!r}")

    print("PASS: radius selection gives a_R = 2*level")
    print("PASS: exact endpoint Orlicz threshold 16P/(K*kappa)")
    print("PASS: layer-cake polynomial power is 2 + 1/kappa")
    print("PASS: theta equal to threshold is included")
    print("PASS: positive exact-rational distribution-tail enclosure")
    print("PASS: malformed and inexact inputs rejected")
    print("NOTE: all PDE/profile/stability inputs remain external hypotheses")


if __name__ == "__main__":
    main()
