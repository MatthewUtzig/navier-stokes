#!/usr/bin/env python3
"""Rigorous rational-interval audit of DSS profile necessary conditions.

Input intervals must be certified enclosures from a proof/certificate. This
program only checks necessary conditions; it cannot establish profile
existence or Navier-Stokes blow-up.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Any


PI_LO = F(333, 106)
PI_HI = F(355, 113)
THREE_EIGHTHS = F(3, 8)
NINE_EIGHTHS = F(9, 8)


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __post_init__(self) -> None:
        if self.lo < 0 or self.hi < self.lo:
            raise ValueError(f"invalid nonnegative interval [{self.lo}, {self.hi}]")


def parse_fraction(value: Any) -> F:
    if isinstance(value, bool):
        raise ValueError("boolean is not a rational endpoint")
    return F(str(value))


def parse_interval(data: dict[str, Any], name: str) -> Interval:
    if not isinstance(data, dict) or "lo" not in data or "hi" not in data:
        raise ValueError(f"{name} must contain exact rational 'lo' and 'hi'")
    return Interval(parse_fraction(data["lo"]), parse_fraction(data["hi"]))


def integer_nth_root(n: int, degree: int) -> int:
    """Return floor(n**(1/degree)) using integer arithmetic only."""
    if n < 0 or degree < 1:
        raise ValueError("integer_nth_root expects n >= 0 and degree >= 1")
    if n < 2 or degree == 1:
        return n
    low, high = 0, 1
    while high**degree <= n:
        high *= 2
    while low + 1 < high:
        mid = (low + high) // 2
        if mid**degree <= n:
            low = mid
        else:
            high = mid
    return low


def rational_nth_root_bounds(value: F, degree: int, bits: int = 96) -> Interval:
    """Enclose value**(1/degree) by dyadic rationals, without floats."""
    if value < 0 or degree < 1 or bits < 1:
        raise ValueError("invalid root-bound arguments")
    if value == 0:
        return Interval(F(0), F(0))
    scale = 1 << bits
    scaled_floor = (value.numerator * scale**degree) // value.denominator
    lower_num = integer_nth_root(scaled_floor, degree)
    lower = F(lower_num, scale)
    if lower**degree == value:
        return Interval(lower, lower)
    return Interval(lower, F(lower_num + 1, scale))


def nu_three_quarters_bounds(nu: Interval, bits: int) -> Interval:
    return Interval(
        rational_nth_root_bounds(nu.lo**3, 4, bits).lo,
        rational_nth_root_bounds(nu.hi**3, 4, bits).hi,
    )


def amplitude_threshold_bounds(nu: Interval, bits: int) -> Interval:
    sqrt6 = rational_nth_root_bounds(F(6), 2, bits)
    nu34 = nu_three_quarters_bounds(nu, bits)
    return Interval(
        3 * sqrt6.lo * PI_LO * nu34.lo,
        3 * sqrt6.hi * PI_HI * nu34.hi,
    )


def cap_amplitude_threshold_bounds(nu: Interval, m_upper: F, bits: int) -> Interval:
    """Weakest threshold allowed by a cap interval with m <= m_upper."""
    if m_upper <= 0:
        raise ValueError("cap excess over 3/8 must be positive")
    if m_upper >= NINE_EIGHTHS:
        return amplitude_threshold_bounds(nu, bits)

    term1 = rational_nth_root_bounds(F(2, 3) * m_upper, 4, bits)
    term2 = rational_nth_root_bounds((F(3, 2) / m_upper) ** 3, 4, bits)
    bracket = Interval(term1.lo + term2.lo / 4, term1.hi + term2.hi / 4)

    root3 = rational_nth_root_bounds(F(3), 4, bits)
    nu34 = nu_three_quarters_bounds(nu, bits)
    c0_inverse = Interval(
        9 * root3.lo * PI_LO / 2,
        9 * root3.hi * PI_HI / 2,
    )
    return Interval(
        c0_inverse.lo * nu34.lo * bracket.lo,
        c0_inverse.hi * nu34.hi * bracket.hi,
    )


def classify_necessary_lower_bound(
    observed: Interval, required: Interval
) -> str:
    if observed.hi < required.lo:
        return "REJECT"
    if observed.lo >= required.hi:
        return "PASS"
    return "INCONCLUSIVE"


def evaluate_candidate(candidate: dict[str, Any], bits: int = 96) -> dict[str, Any]:
    provenance = str(candidate.get("provenance", "unspecified"))
    certified = candidate.get("all_bounds_certified") is True
    cap_scope = candidate.get("cap_scope") == "global"

    if not certified:
        return {
            "overall": "INCONCLUSIVE_UNCERTIFIED_INPUT",
            "provenance": provenance,
            "reason": "All input intervals must be rigorously certified before rejection or acceptance.",
        }

    nu = parse_interval(candidate.get("nu"), "nu")
    x = parse_interval(candidate.get("X_peak"), "X_peak")
    y = parse_interval(candidate.get("Y_peak"), "Y_peak")
    cap = parse_interval(candidate.get("lambda_max_global_cap"), "lambda_max_global_cap")
    if nu.lo <= 0 or x.lo <= 0:
        raise ValueError("nu and X_peak lower endpoints must be positive")

    ratio2_lo = y.lo**2 / x.hi**2
    ratio2_hi = y.hi**2 / x.lo**2
    required_cap = Interval(
        THREE_EIGHTHS + F(3, 2) * nu.lo * ratio2_lo,
        THREE_EIGHTHS + F(3, 2) * nu.hi * ratio2_hi,
    )
    amplitude_required = amplitude_threshold_bounds(nu, bits)
    amplitude_status = classify_necessary_lower_bound(x, amplitude_required)
    floor_status = (
        classify_necessary_lower_bound(cap, required_cap)
        if cap_scope else "INCONCLUSIVE_NO_GLOBAL_CAP"
    )

    tests: dict[str, Any] = {
        "amplitude_floor": {
            "status": amplitude_status,
            "observed_X_peak": interval_json(x),
            "required_X_peak": interval_json(amplitude_required),
        },
        "peak_strain_eigenvalue_floor": {
            "status": floor_status,
            "observed_global_cap": interval_json(cap),
            "required_cap": interval_json(required_cap),
        },
    }

    fractions: dict[str, Any] = {}
    cap_amplitude_status = "INCONCLUSIVE_NO_GLOBAL_CAP"
    if cap_scope and cap.hi > THREE_EIGHTHS:
        m_upper = cap.hi - THREE_EIGHTHS
        cap_required = cap_amplitude_threshold_bounds(nu, m_upper, bits)
        cap_amplitude_status = classify_necessary_lower_bound(x, cap_required)
        tests["cap_amplitude_tradeoff"] = {
            "status": cap_amplitude_status,
            "cap_excess_upper": str(m_upper),
            "required_X_peak": interval_json(cap_required),
        }

        superlevel_fraction = (
            3 * nu.lo * ratio2_lo / (2 * m_upper)
        )
        biaxial_fraction = (
            3 * (nu.lo * ratio2_lo + F(1, 4)) / (2 * cap.hi)
        )
        fractions = {
            "strain_energy_fraction_above_lambda_3_8_lower": str(superlevel_fraction),
            "strain_energy_fraction_det_negative_lower": str(biaxial_fraction),
        }
        if superlevel_fraction > 1 or biaxial_fraction > 1:
            tests["concentration_fraction_consistency"] = {"status": "REJECT"}
        else:
            tests["concentration_fraction_consistency"] = {"status": "PASS"}
    else:
        tests["cap_amplitude_tradeoff"] = {"status": cap_amplitude_status}

    if not cap_scope:
        tests["global_cap_scope"] = {"status": "INCONCLUSIVE", "reason": "lambda_max bound is not marked global"}
    else:
        tests["global_cap_scope"] = {"status": "PASS"}

    statuses = [entry["status"] for entry in tests.values()]
    if "REJECT" in statuses:
        overall = "REJECT"
    elif any(status.startswith("INCONCLUSIVE") or status == "INCONCLUSIVE" for status in statuses):
        overall = "INCONCLUSIVE"
    else:
        overall = "NOT_REJECTED_BY_NECESSARY_TESTS"

    return {
        "overall": overall,
        "provenance": provenance,
        "all_bounds_certified": certified,
        "cap_scope": candidate.get("cap_scope"),
        "necessary_tests": tests,
        "concentration_lower_bounds": fractions,
        "note": "NOT_REJECTED is not proof of a profile, regularity failure, or blow-up.",
    }


def interval_json(value: Interval) -> dict[str, str]:
    return {"lo": str(value.lo), "hi": str(value.hi)}


def self_test() -> None:
    root = rational_nth_root_bounds(F(6), 2, 80)
    assert root.lo**2 <= 6 <= root.hi**2
    assert root.hi - root.lo <= F(1, 1 << 80)

    nu = Interval(F(1), F(1))
    global_threshold = amplitude_threshold_bounds(nu, 80)
    cap_at_join = cap_amplitude_threshold_bounds(nu, F(9, 8), 80)
    assert cap_at_join.lo <= global_threshold.hi
    assert global_threshold.lo <= cap_at_join.hi
    cap_below_join = cap_amplitude_threshold_bounds(nu, F(1, 2), 80)
    assert cap_below_join.lo > global_threshold.lo

    consistent = {
        "provenance": "synthetic self-test only",
        "all_bounds_certified": True,
        "cap_scope": "global",
        "nu": {"lo": "1", "hi": "1"},
        "X_peak": {"lo": "100", "hi": "101"},
        "Y_peak": {"lo": "1", "hi": "2"},
        "lambda_max_global_cap": {"lo": "10", "hi": "11"},
    }
    assert evaluate_candidate(consistent, 80)["overall"] == "NOT_REJECTED_BY_NECESSARY_TESTS"

    impossible = {
        **consistent,
        "X_peak": {"lo": "1", "hi": "1"},
        "Y_peak": {"lo": "1", "hi": "1"},
        "lambda_max_global_cap": {"lo": "1/4", "hi": "3/10"},
    }
    assert evaluate_candidate(impossible, 80)["overall"] == "REJECT"

    unverified = {**impossible, "all_bounds_certified": False}
    assert evaluate_candidate(unverified, 80)["overall"] == "INCONCLUSIVE_UNCERTIFIED_INPUT"
    local_cap = {**consistent, "cap_scope": "peak_time_only"}
    assert evaluate_candidate(local_cap, 80)["overall"] == "INCONCLUSIVE"
    print("PASS: dyadic rational-root enclosures")
    print("PASS: amplitude and cap-amplitude threshold enclosures")
    print("PASS: synthetic consistent / impossible / uncertified cases")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", nargs="?", help="JSON candidate interval file")
    parser.add_argument("--bits", type=int, default=96, help="dyadic root enclosure precision")
    parser.add_argument("--self-test", action="store_true", help="run exact-rational regression tests")
    args = parser.parse_args()

    if args.self_test:
        self_test()
        return
    if not args.candidate:
        parser.error("provide a candidate JSON file or use --self-test")
    candidate = json.loads(Path(args.candidate).read_text(encoding="utf-8"))
    report = evaluate_candidate(candidate, args.bits)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
