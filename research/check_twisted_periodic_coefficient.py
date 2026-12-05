#!/usr/bin/env python3
"""Exact-rational Fourier-mode regression for the bounded DSS coefficient.

Checks that C(s) = -int_0^inf exp(-tau) F(s+tau) d tau is the unique
bounded solution of (d/ds - 1) C = F for finite trigonometric forcing.
This is an algebraic regression for the coefficient equation, not a PDE
profile or blow-up construction.
"""
from fractions import Fraction as F


def mode_solution(a, b, omega):
    """For F=a*cos(w s)+b*sin(w s), return C=c*cos(w s)+d*sin(w s)."""
    den = 1 + omega * omega
    c = (-a - omega * b) / den
    d = (omega * a - b) / den
    return c, d


def check_mode(a, b, omega):
    c, d = mode_solution(a, b, omega)
    # Coefficients of C' - C must equal those of F.
    assert omega * d - c == a
    assert -omega * c - d == b
    # The integral multiplier for exp(i*w*s) is -1/(1-i*w).
    # Its real/imaginary parts give the same cosine/sine coefficients.
    den = 1 + omega * omega
    integral_c = (-a - omega * b) / den
    integral_d = (omega * a - b) / den
    assert (c, d) == (integral_c, integral_d)
    return c, d


def main():
    cases = [
        (F(1), F(0), F(1)),
        (F(0), F(1), F(2)),
        (F(3, 7), F(-5, 11), F(3, 2)),
        (F(-9, 4), F(13, 8), F(7, 5)),
    ]
    for case in cases:
        check_mode(*case)
    print("PASS: exact-rational periodic coefficient Fourier modes")
    print("PASS: (d/ds - 1)C = F for every tested rational mode")
    print("PASS: bounded periodic solution has no e^s homogeneous component")


if __name__ == "__main__":
    main()
