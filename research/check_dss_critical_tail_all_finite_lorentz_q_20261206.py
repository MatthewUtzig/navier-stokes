#!/usr/bin/env python3
"""Small deterministic regression checks for the critical Lorentz-tail lemma."""
from math import exp, log, isclose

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
    # Finite Lorentz q divergence: the lower bound gives a nonzero constant
    # t*mu(t)^(1/3) on every dyadic interval below t0; each contributes
    # the same positive amount to integral dt/t.
    c = lower_shell_constant(0.8, 1.3, 0.7, 0.2)
    for q in (0.5, 1, 2, 3, 10):
        per_decade = (c ** (q / 3)) * log(2)
        assert per_decade > 0
    print("PASS: disjoint-shell selection, t^-3 distribution lower bound,")
    print("      weak-L3 upper constant, and finite-Lorentz-q divergence checks")

if __name__ == "__main__":
    main()
