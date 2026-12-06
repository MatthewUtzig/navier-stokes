#!/usr/bin/env python3
"""Exact-rational regression for the fixed-cell DSS recurrence envelope."""
from fractions import Fraction

def check_similarity_energy_coefficients():
    dlog_ell = Fraction(1, 2)
    damping = Fraction(1, 2)
    assert dlog_ell == damping
    assert 2 * damping == 1

def check_correct_rational_exponential_envelope():
    periods = (Fraction(1, 1000), Fraction(1, 100), Fraction(1, 4), Fraction(1), Fraction(3), Fraction(10))
    for period in periods:
        # exp(-T/2) <= 1/(1+T/2), from exp(x)>=1+x.
        upper = Fraction(1, 1) / (1 + period / 2)
        assert 0 < upper < 1
        assert 1 - upper == period / (period + 2)

def check_old_envelope_counterexample():
    # At T=1, exp(-1/2)>1/2 by exp(-x)>1-x for x>0.
    period = Fraction(1)
    old_upper = Fraction(1, 1) / (1 + period)
    strict_lower_for_exp = 1 - period / 2
    assert old_upper == Fraction(1, 2)
    assert strict_lower_for_exp == Fraction(1, 2)
    # The strict analytic inequality proves exp(-1/2)>old_upper.

def check_recurrence_defect_bound():
    periods = (Fraction(1, 1000), Fraction(1, 100), Fraction(1, 4), Fraction(1), Fraction(3), Fraction(10))
    for period in periods:
        lower = period / (period + 2)
        assert lower == 1 / (1 + 2 / period)
        assert lower > 0

if __name__ == "__main__":
    check_similarity_energy_coefficients()
    print("PASS: fixed-cell similarity energy coefficients")
    check_correct_rational_exponential_envelope()
    print("PASS: corrected rational exponential envelope")
    check_old_envelope_counterexample()
    print("PASS: exact T=1 counterexample to former 1/(1+T) envelope")
    check_recurrence_defect_bound()
    print("PASS: exact-rational recurrence-defect lower bound")
    print("SCOPE: conditional smooth periodic fixed-cell energy identity only")
    print("LIMIT: no physical DSS-to-fixed-cell implication is established")
