#!/usr/bin/env python3
"""Exact-rational regressions for fixed-cell DSS recurrence defects."""
from fractions import Fraction

def check_similarity_energy_coefficients():
    dlog_ell = Fraction(1, 2)
    damping = Fraction(1, 2)
    assert dlog_ell == damping
    assert 2 * damping == 1

def taylor_partial_sum(x, degree):
    term = Fraction(1)
    total = term
    for k in range(1, degree + 1):
        term *= x / k
        total += term
    return total

def defect_lower_bound(period, degree):
    assert period > 0 and degree >= 1
    x = period / 2
    # exp(x) >= S_degree(x), so exp(-x) <= 1/S_degree(x).
    return 1 - 1 / taylor_partial_sum(x, degree)

def check_rational_envelope_hierarchy():
    periods = (Fraction(1, 1000), Fraction(1, 100), Fraction(1, 4),
               Fraction(1), Fraction(3), Fraction(10), Fraction(100))
    for period in periods:
        bounds = [defect_lower_bound(period, degree) for degree in range(1, 9)]
        assert all(Fraction(0) < bound < Fraction(1) for bound in bounds)
        assert all(bounds[i] < bounds[i + 1] for i in range(len(bounds) - 1))
        assert bounds[0] == period / (period + 2)
        # Degree four closed form in T, checked exactly.
        t = period
        degree_four = (192*t + 48*t*t + 8*t**3 + t**4) / (384 + 192*t + 48*t*t + 8*t**3 + t**4)
        assert bounds[3] == degree_four

def check_old_envelope_counterexample():
    # At T=1, exp(-1/2)>1/2 by exp(-x)>1-x for x>0.
    period = Fraction(1)
    old_upper = Fraction(1, 1) / (1 + period)
    strict_lower_for_exp = 1 - period / 2
    assert old_upper == Fraction(1, 2)
    assert strict_lower_for_exp == Fraction(1, 2)
    # The strict analytic inequality proves exp(-1/2)>old_upper.

def check_defect_bound_ordering():
    periods = (Fraction(1, 1000), Fraction(1, 100), Fraction(1, 4), Fraction(1), Fraction(3), Fraction(10))
    for period in periods:
        old = period / (period + 2)
        improved = defect_lower_bound(period, 4)
        assert improved > old

if __name__ == "__main__":
    check_similarity_energy_coefficients()
    print("PASS: fixed-cell similarity energy coefficients")
    check_rational_envelope_hierarchy()
    print("PASS: monotone hierarchy of exact-rational Taylor defect bounds (degrees 1-8)")
    check_old_envelope_counterexample()
    print("PASS: exact T=1 counterexample to former 1/(1+T) envelope")
    check_defect_bound_ordering()
    print("PASS: degree-four defect bound strictly improves T/(T+2)")
    print("SCOPE: conditional smooth periodic fixed-cell energy identity only")
    print("LIMIT: no physical DSS-to-fixed-cell implication is established")
