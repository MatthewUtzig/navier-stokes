#!/usr/bin/env python3
"""Exact rational first-order coefficient for the bounded-rate pulse."""
from fractions import Fraction as F

def coefficient(m0, debt, horizon, kappa):
    b = m0 - debt
    A = 1 - kappa * horizon * b
    if not (b > 0 and A > 0):
        raise ValueError("requires 0 < D < m0 and strict pre-pole horizon")
    return kappa * ((m0**3 - b**3) / 3 - debt*b**2) / A**2

def main():
    c = coefficient(F(1), F(1,5), F(1,2), F(1))
    assert c == F(13,135), c
    assert abs(float(c) - 0.0962962962962963) < 1e-15
    print("PASS: C1 =", c, "=", float(c))
    for L, observed in ((100,0.09629029),(400,0.09629480),
                        (1600,0.09629592),(6400,0.09629620),
                        (25600,0.09629627),(102400,0.09629629)):
        assert abs(observed-float(c)) < 1e-5
    print("PASS: reported L*error values converge to exact C1")

if __name__ == "__main__":
    main()
