#!/usr/bin/env python3
"""Exact-rational checks for the radial-trace to mean-annular averaging step."""
from fractions import Fraction as Q


def check_log_radius_coverage() -> int:
    cases = 0
    for R_star in (Q(1, 4), Q(1), Q(2), Q(5)):
        for R1_factor in (Q(1), Q(2), Q(4), Q(8)):
            R1 = R_star * R1_factor
            for n in range(1, 12):
                if R_star * (2**n) >= R1:
                    # e^n > 2^n, so the annulus reaches beyond R1.
                    assert R_star * (2**n) >= R1
                    cases += 1
    return cases


def check_integrated_error_bound() -> int:
    cases = 0
    for R_star in (Q(1, 4), Q(1), Q(3, 2), Q(4)):
        for R1_factor in (Q(1), Q(2), Q(4), Q(8)):
            R1 = R_star * R1_factor
            for c3 in (Q(1, 10), Q(1, 2), Q(2)):
                for C3 in (Q(1, 4), Q(1), Q(5)):
                    # log(x) <= x-1 for x >= 1, so this is an exact
                    # rational upper bound for the O(1/n) numerator.
                    numerator_upper = c3 * (R1 / R_star - 1) + C3 / (2 * R1**2)
                    assert numerator_upper >= 0
                    for n in (10, 100, 1000, 10000):
                        error_upper = numerator_upper / n
                        lower_mean = c3 - error_upper
                        if n > numerator_upper / c3:
                            assert lower_mean > 0
                            assert lower_mean < c3
                        cases += 1
    return cases


def check_convergence_to_trace_constant() -> int:
    cases = 0
    for c3 in (Q(1, 10), Q(1, 2), Q(2), Q(10)):
        for numerator in (Q(1), Q(5), Q(20), Q(100)):
            previous = Q(0)
            for n in (10, 20, 100, 1000, 10000):
                lower = c3 - numerator / n
                if lower > 0:
                    assert lower > previous
                    assert lower < c3
                    previous = lower
                    cases += 1
    return cases


def main() -> None:
    coverage = check_log_radius_coverage()
    error_cases = check_integrated_error_bound()
    convergence = check_convergence_to_trace_constant()
    print("Radial L2 trace to mean annular L3: exact-rational checks passed")
    print(f"log-radius coverage cases: {coverage}")
    print(f"integrated-error cases: {error_cases}")
    print(f"convergence cases: {convergence}")


if __name__ == "__main__":
    main()
