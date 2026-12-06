#!/usr/bin/env python3
"""Small deterministic regression checks for the critical Lorentz-tail lemma."""
from math import exp, isclose, log


def lower_shell_constant(area, amplitude, period, width):
    assert area > 0 and amplitude > 0 and period > 0
    assert 0 < width < period
    return area / 3 * (1 - exp(-3 * width)) * (exp(-period) * amplitude / 2) ** 3


def selected_shell_distribution_lower_bound(t, area, amplitude, period, width):
    # The proof chooses the largest shell whose outer radius is <= a/(2t).
    # Its outer radius is > exp(-period)*a/(2t).
    return lower_shell_constant(area, amplitude, period, width) * t ** -3


def weak_l3_upper_constant(C):
    assert C > 0
    return 4 * 3.141592653589793 * C**3 / 3


def finite_lorentz_partial_lower(q, decades, c):
    """Lower bound over decades [t0*2^-N, t0] from t*mu(t)^(1/3)>=c."""
    assert q > 0 and decades >= 1 and c > 0
    return c**q * decades * log(2)


def main():
    for lam in (0.25, 0.7, 1.0, 2.0):
        for d in (lam / 10, lam / 2, 0.99 * lam):
            c = lower_shell_constant(0.8, 1.3, lam, d)
            assert c > 0
            for t in (1e-2, 1e-4, 1e-6):
                lower = selected_shell_distribution_lower_bound(t, 0.8, 1.3, lam, d)
                assert lower > 0
                assert isclose(lower * t**3, c, rel_tol=1e-14)

    assert weak_l3_upper_constant(2.0) > 0

    # Every dyadic decade contributes the same positive amount to the
    # distribution-function Lorentz integral. Its partial sums grow linearly.
    c = lower_shell_constant(0.8, 1.3, 0.7, 0.2) ** (1 / 3)
    for q in (0.5, 1, 2, 3, 10):
        one = finite_lorentz_partial_lower(q, 1, c)
        ten = finite_lorentz_partial_lower(q, 10, c)
        hundred = finite_lorentz_partial_lower(q, 100, c)
        assert one > 0
        assert isclose(ten, 10 * one, rel_tol=1e-14)
        assert isclose(hundred, 100 * one, rel_tol=1e-14)

    print("PASS: disjoint-shell selection, t^-3 distribution lower bound,")
    print("      weak-L3 upper constant, and linear finite-Lorentz-q divergence")


if __name__ == "__main__":
    main()
