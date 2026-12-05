#!/usr/bin/env python3
"""Exact-rational checks for fractional DSS homogeneous-Sobolev scaling."""
from fractions import Fraction as Q

def exponent(sigma: Q, dimension: int = 3) -> Q:
    return -Q(1, 2) + Q(dimension, 4) - sigma / 2

def main() -> None:
    assert exponent(Q(1)) == Q(-1, 4)
    assert exponent(Q(1, 2)) == Q(0)
    assert exponent(Q(3, 4)) == Q(-1, 8)
    assert exponent(Q(2, 3)) == Q(-1, 12)
    for sigma in (Q(51,100), Q(2,3), Q(3,4), Q(1)):
        assert exponent(sigma) < 0
        assert sigma / 2 - Q(1,4) > 0
    for sigma in (Q(0), Q(1,4), Q(1,2)):
        assert exponent(sigma) >= 0
    print("PASS: fractional Hdot^sigma scaling and critical threshold sigma=1/2")

if __name__ == "__main__":
    main()
