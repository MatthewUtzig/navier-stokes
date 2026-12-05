#!/usr/bin/env python3
"""Exact-rational checks for the characteristic-tail/Floquet-H1 bridge.

Checks period and trace normalization, the curl-mass coefficient conversion,
the stated W1-infinity cylinder envelopes, and the Floquet gap constant.
It does not prove weak-* compactness, divergence-free convergence, or the
Floquet-Hodge spectral theorem.
"""
from fractions import Fraction as F


def floquet_period(full_dss_period: F) -> F:
    if full_dss_period <= 0:
        raise ValueError("DSS period must be positive")
    return full_dss_period / 2


def floquet_mass_from_trace(trace_limit: F) -> F:
    if trace_limit <= 0:
        raise ValueError("trace limit must be positive")
    return trace_limit / 2


def curl_mass_lower(trace_limit: F, log_derivative_mass: F) -> F:
    if trace_limit <= 0 or log_derivative_mass < 0:
        raise ValueError("invalid trace or derivative mass")
    return F(2, 3) * trace_limit + log_derivative_mass


def floquet_gap_constant(kappa: F) -> F:
    if kappa <= 0:
        raise ValueError("Floquet frequency gap must be positive")
    return min(F(2, 3), kappa**2)


def cylinder_h1_upper_bounds(period: F, c0: F, c1: F) -> tuple[F, F, F]:
    """Use 4*pi < 88/7 and Lambda=P/2 for the three H1 terms."""
    if period <= 0 or min(c0, c1) < 0:
        raise ValueError("invalid profile tail constants")
    lam = floquet_period(period)
    area_upper = F(88, 7)  # strict upper bound for 4*pi
    mass = area_upper * lam * c0**2
    log_derivative = area_upper * lam * (c0 + c1)**2
    angular_derivative = area_upper * lam * c1**2
    return mass, log_derivative, angular_derivative


def check_trace_normalization() -> int:
    cases = 0
    for period, trace in (
        (F(2, 3), F(5, 7)),
        (F(7, 4), F(11, 5)),
        (F(9, 2), F(13, 8)),
    ):
        lam = floquet_period(period)
        floquet_mass = floquet_mass_from_trace(trace)
        assert lam == period / 2
        assert floquet_mass == trace / 2
        assert trace == 2 * floquet_mass
        cases += 1
    return cases


def check_curl_mass_conversion() -> int:
    cases = 0
    for trace, derivative in (
        (F(1, 3), F(0)),
        (F(7, 4), F(2, 9)),
        (F(11, 8), F(5, 6)),
    ):
        mass = floquet_mass_from_trace(trace)
        defect_lower = derivative
        curl_lower = curl_mass_lower(trace, derivative)
        assert curl_lower == F(4, 3) * mass + defect_lower
        assert curl_lower >= F(2, 3) * trace
        cases += 1
    return cases


def check_h1_envelopes() -> int:
    cases = 0
    for period, c0, c1 in (
        (F(1, 2), F(3), F(5, 2)),
        (F(7, 3), F(2, 7), F(4, 9)),
        (F(5), F(11, 4), F(7, 5)),
    ):
        mass, log_d, angular_d = cylinder_h1_upper_bounds(period, c0, c1)
        lam = period / 2
        assert mass == F(88, 7) * lam * c0**2
        assert log_d == F(88, 7) * lam * (c0 + c1)**2
        assert angular_d == F(88, 7) * lam * c1**2
        assert mass >= 0 and log_d >= 0 and angular_d >= 0
        cases += 1
    return cases


def check_floquet_gap() -> int:
    cases = 0
    for kappa in (F(1, 10), F(1, 2), F(1), F(3, 2), F(2)):
        gap = floquet_gap_constant(kappa)
        assert gap > 0
        assert gap <= F(2, 3)
        assert gap <= kappa**2
        cases += 1
    return cases


def main() -> None:
    trace = check_trace_normalization()
    curl = check_curl_mass_conversion()
    h1 = check_h1_envelopes()
    gap = check_floquet_gap()
    print("DSS_CHARACTERISTIC_TAIL_FLOQUET_H1=PASS")
    print(f"PASS: {trace} exact trace/Floquet period normalizations")
    print(f"PASS: {curl} exact curl-mass coefficient conversions")
    print(f"PASS: {h1} W1-infinity-to-cylinder-H1 envelope cases")
    print(f"PASS: {gap} Floquet gap-constant cases")
    print("NOTE: PDE limit, divergence-free passage and spectral theorem remain analytical inputs")


if __name__ == "__main__":
    main()
