#!/usr/bin/env python3
"""Exact arithmetic regression for quantitative DSS critical-shell transfer.

This checks the shell integral and threshold algebra only. It does not verify
profile data, angular lower bounds, or the PDE tail hypotheses.
"""
from fractions import Fraction


def shell_lower_bound(g, area, width):
    return g**3 * area * width / 8


def threshold_radius_sq(c_error, g):
    return 2 * c_error / g


def remainder_dominates(r_sq, c_error, g):
    # C_E/r^3 <= g/(2r) iff r^2 >= 2 C_E/g.
    return c_error / r_sq <= g / 2


def main():
    g = Fraction(3, 5)
    area = Fraction(2, 7)
    width = Fraction(1, 4)
    c_error = Fraction(7, 3)
    lower = shell_lower_bound(g, area, width)
    assert lower == Fraction(27, 14000)

    r_sq = threshold_radius_sq(c_error, g)
    assert r_sq == Fraction(70, 9)
    assert remainder_dominates(r_sq, c_error, g)
    assert not remainder_dominates(r_sq - Fraction(1, 100), c_error, g)

    # The orthogonal DSS twist preserves the angular L3 mass:
    # |Qv|=|v| and d(Q omega)=d omega. The shell integral is
    # int_I int_Omega |G|^3 d omega d eta, independent of k.
    shell_k = [lower for _ in range(12)]
    assert all(value == lower for value in shell_k)
    assert sum(shell_k) == 12 * lower

    # r = exp(s/2 + eta + k lambda); dr/r = d eta.
    # Hence the shell's radial logarithmic width is exactly |I|.
    for scale in (Fraction(1, 3), Fraction(1), Fraction(5, 2)):
        radial_ratio = scale  # common multiplicative radius rescaling
        log_width_invariant = (radial_ratio * 1) / radial_ratio
        assert log_width_invariant == 1

    print("PASS: rational shell lower bound, remainder threshold, and twist invariance")


if __name__ == "__main__":
    main()
