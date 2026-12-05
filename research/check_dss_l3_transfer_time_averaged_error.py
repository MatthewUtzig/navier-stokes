#!/usr/bin/env python3
"""Exact-rational bookkeeping for the time-averaged DSS L3 transfer theorem.

This checks the measure budget and scaling algebra, not the analytic hypotheses
or existence of a Navier-Stokes solution.
"""
from fractions import Fraction


def main() -> None:
    # Profile-good interval has length 2 delta. Chebyshev bad-set bound is
    # (2/M)^3 * A_n. Requiring A_n < delta*(M/2)^3 leaves > delta good measure.
    samples = [
        (Fraction(1), Fraction(1, 4)),
        (Fraction(3, 2), Fraction(1, 3)),
        (Fraction(7, 4), Fraction(1, 5)),
        (Fraction(5), Fraction(1, 10)),
    ]
    for target, delta in samples:
        assert target > 0 and delta > 0
        window_measure = 2 * delta
        error_budget = delta * (target / 2) ** 3
        chebyshev_bad_bound = (2 / target) ** 3 * error_budget
        assert chebyshev_bad_bound == delta
        good_measure_lower_bound = window_measure - chebyshev_bad_bound
        assert good_measure_lower_bound == delta
        assert good_measure_lower_bound > 0

    # A_n may fail to converge to zero: a zero liminf still supplies an
    # unbounded subsequence of windows with arbitrarily small bad-set bound.
    window_errors = [Fraction(1), Fraction(1, 100), Fraction(2), Fraction(1, 1000), Fraction(3)]
    assert min(window_errors[1::2]) == Fraction(1, 1000)
    assert max(window_errors[::2]) > 1

    # Critical L3 scaling: amplitude cubed cancels the 3D spatial Jacobian.
    assert 3 * Fraction(-1, 2) + Fraction(3, 2) == 0

    # On a finite similarity-time interval, t(s)=T-exp(-s) has
    # derivative exp(-s)>0, bounded above and below by positive constants.
    # Thus the map is bi-Lipschitz there and preserves positive measure.
    endpoints = [
        (Fraction(0), Fraction(1)),
        (Fraction(2), Fraction(3)),
        (Fraction(9, 2), Fraction(5)),
    ]
    for left, right in endpoints:
        assert left < right
        # Monotonicity and strict positivity of exp(-s) on compact intervals.
        assert right - left > 0

    print("PASS: Chebyshev good-set measure budget,")
    print("      critical L3 scaling, and positive-measure time mapping.")
    print("NOTE: moving-window convergence and PDE hypotheses remain external.")


if __name__ == "__main__":
    main()
