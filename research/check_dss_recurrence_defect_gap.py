#!/usr/bin/env python3
"""Floating-point sanity checks for the exact DSS recurrence-defect bound."""
from math import exp, sqrt, isclose


def defect_lower_bound(period: float, normalized_dissipation: float) -> float:
    remaining = exp(-period) - normalized_dissipation
    if period <= 0 or normalized_dissipation < 0 or remaining < -1e-14:
        raise ValueError("outside the admissible parameter range")
    return 1.0 - sqrt(max(remaining, 0.0))


def main():
    checks = 0
    for period in (0.05, 0.1, 0.5, 1.0, 2.0, 4.0):
        baseline = 1.0 - exp(-period / 2.0)
        previous = -1.0
        for fraction in (0.0, 0.1, 0.25, 0.5, 0.9, 1.0):
            d = fraction * exp(-period)
            bound = defect_lower_bound(period, d)
            assert bound + 1e-14 >= baseline
            assert bound + 1e-14 >= previous
            previous = bound
            checks += 1
        assert isclose(
            defect_lower_bound(period, 0.0), baseline,
            rel_tol=1e-13, abs_tol=1e-14,
        )
    print(f"PASS: {checks} recurrence-defect bound sanity checks")
    print("LIMIT: floating-point formula checks only; analytic proof is in the note")


if __name__ == "__main__":
    main()
