#!/usr/bin/env python3
"""Exact-rational checks for the conditional physical finite-Lorentz lemma.

The fixture is synthetic. This checks algebraic constants and a sample
stability-shift inequality; it does not check the PDE hypotheses or profile.
"""
from __future__ import annotations

from fractions import Fraction
import json


def integer_nth_root_floor(n: int, degree: int) -> int:
    if n < 0 or degree <= 0:
        raise ValueError("n must be nonnegative and degree positive")
    if n < 2:
        return n
    lo = 0
    hi = 1 << ((n.bit_length() + degree - 1) // degree + 1)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**degree <= n:
            lo = mid
        else:
            hi = mid
    return lo


def nth_root_lower(value: Fraction, degree: int, bits: int = 80) -> Fraction:
    if value < 0:
        raise ValueError("root input must be nonnegative")
    scale = 1 << (degree * bits)
    scaled = (value.numerator * scale) // value.denominator
    root = integer_nth_root_floor(scaled, degree)
    result = Fraction(root, 1 << bits)
    assert result**degree <= value
    return result


def nth_root_upper(value: Fraction, degree: int, bits: int = 80) -> Fraction:
    lower = nth_root_lower(value, degree, bits)
    if lower**degree == value:
        return lower
    result = lower + Fraction(1, 1 << bits)
    assert result**degree >= value
    return result


def exp_lower(x: Fraction, terms: int = 80) -> Fraction:
    """Taylor partial sum: a rational lower bound for exp(x), x >= 0."""
    if x < 0:
        raise ValueError("x must be nonnegative")
    total = Fraction(1)
    term = Fraction(1)
    for n in range(1, terms + 1):
        term *= x / n
        total += term
    return total


def exp_upper(x: Fraction, terms: int = 80) -> Fraction:
    """Taylor sum plus a geometric tail bound: upper bound for exp(x)."""
    if x < 0:
        raise ValueError("x must be nonnegative")
    total = Fraction(1)
    term = Fraction(1)
    for n in range(1, terms + 1):
        term *= x / n
        total += term
    ratio = x / (terms + 2)
    if ratio >= 1:
        raise ValueError("increase Taylor terms until tail ratio is below one")
    next_term = term * x / (terms + 1)
    tail = next_term / (1 - ratio)
    return total + tail


def exp_negative_lower(x: Fraction) -> Fraction:
    return 1 / exp_upper(x)


def exp_negative_upper(x: Fraction) -> Fraction:
    return 1 / exp_lower(x)


def ceil_fraction(x: Fraction) -> int:
    return (x.numerator + x.denominator - 1) // x.denominator


def main() -> None:
    # Synthetic positive inputs. No value here is taken from the missing
    # Alpoge-Buckmaster certificate.
    phase_length = Fraction(1)
    shell_length = Fraction(1, 4)
    dss_period = Fraction(2)
    c = Fraction(2)
    tangent_mass = Fraction(1, 10)
    tail_cap = Fraction(2)
    pi_upper = Fraction(22, 7)

    assert 0 < shell_length < dss_period / 2
    spacing_upper = exp_negative_upper(dss_period / 2)
    assert c * spacing_upper < 1, "log-level intervals are not certified disjoint"

    volume_product_upper = 4 * pi_upper * phase_length * shell_length
    shell_section_upper = 4 * pi_upper * shell_length
    eta_cube_lower = tangent_mass / (4 * volume_product_upper)
    eta_lower = nth_root_lower(eta_cube_lower, 3)

    mu_lower = tangent_mass / (4 * tail_cap**3)
    section_threshold = mu_lower / (2 * phase_length)
    section_root_lower = nth_root_lower(section_threshold, 3)
    phase_set_lower = mu_lower / (2 * shell_section_upper)
    shell_fraction_lower = phase_set_lower / (2 * phase_length)

    exp_minus_shell_lower = exp_negative_lower(shell_length)
    L0_lower = eta_lower * exp_minus_shell_lower * section_root_lower / c
    log_c_lower = (c - 1) / c
    assert L0_lower > 0
    assert phase_set_lower > 0
    assert shell_fraction_lower > 0
    assert phase_set_lower <= phase_length / 2

    # A finite-volume L6 -> L^{3,q} bound uses |B_R|^(1/6).
    # 4*pi/3 <= 88/21 because pi <= 22/7.
    volume_factor_upper = nth_root_upper(Fraction(88, 21), 6)
    radius_upper = Fraction(1_000_000)
    radius_half_upper = Fraction(1_000)
    assert radius_half_upper**2 >= radius_upper

    stability_constant = Fraction(1)
    kappa = Fraction(1, 2)
    phase_min = Fraction(0)
    period_shift = 30
    exponent = kappa * (phase_min + period_shift * dss_period)
    error_upper = (
        2
        * stability_constant
        * volume_factor_upper
        * radius_half_upper
        * exp_negative_upper(exponent)
    )
    assert error_upper <= L0_lower / 4, "chosen period shift does not absorb the Lorentz error"

    # Ensure the profile lower-bound bracket is at least one, so subtracting
    # L0/4 leaves at least one quarter of the full shell-count expression.
    k_min = max(0, ceil_fraction(1 / (shell_fraction_lower * log_c_lower)) - 1)
    k = max(10_000, k_min)
    lorentz_bracket_lower = shell_fraction_lower * (k + 1) * log_c_lower
    assert lorentz_bracket_lower >= 1

    q_bounds = {}
    for q in (1, 2, 4):
        root_lower = nth_root_lower(lorentz_bracket_lower, q)
        physical_lower = (L0_lower / 4) * root_lower
        assert physical_lower > 0
        q_bounds[str(q)] = {
            "bracket_root_lower": str(root_lower),
            "physical_Lorentz_lower": str(physical_lower),
        }

    report = {
        "synthetic_fixture": True,
        "spacing_upper_for_exp_minus_S_over_2": str(spacing_upper),
        "eta_lower": str(eta_lower),
        "mu_lower": str(mu_lower),
        "section_threshold_lower": str(section_threshold),
        "phase_set_measure_lower": str(phase_set_lower),
        "shell_fraction_lower": str(shell_fraction_lower),
        "L0_lower": str(L0_lower),
        "log_c_lower": str(log_c_lower),
        "stability_error_upper": str(error_upper),
        "k_min_for_bracket_ge_one": k_min,
        "tested_shell_count_index": k,
        "lorentz_bounds": q_bounds,
        "status": "PASS",
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
