#!/usr/bin/env python3
"""Exact rational exponent and threshold checks for the averaged closure."""
from fractions import Fraction as F


def main():
    q = F(6, 5)
    p = F(4, 3) - q
    low_l2 = (4 - q) / 2
    low_l6 = 3 * q / 2
    assert p == F(2, 15)
    assert low_l2 == F(7, 5)
    assert low_l6 == F(9, 5)
    assert low_l2 + low_l6 == q + 2
    assert low_l6 <= 2  # permits time Jensen from the mean-square Laplacian

    # Tail Q^((q+2)/2) <= R^(-p) Q^(5/3) for Q>R^2.
    tail_gap = F(5, 3) - (q + 2) / 2
    assert tail_gap == F(1, 15)
    assert 2 * tail_gap == p

    # The 10/3 space-time moment uses the L2/L6 exponents 4/3 and 2.
    assert F(4, 3) + 2 == F(10, 3)

    # u0^2 = (2/3)*q/(q+2) = 1/4; R0 = q*c/u0 = 3/5.
    u0_sq = F(2, 3) * q / (q + 2)
    assert u0_sq == F(1, 4)
    r0 = q * F(1, 4) / F(1, 2)
    assert r0 == F(3, 5)
    assert q * (F(1, 4) / r0) / F(1, 2) == 1

    # B/A = C_S^(1/5) X_*^(-1/15) D^(1/5).
    assert F(2) - low_l6 == F(1, 5)
    assert F(4, 3) - low_l2 == F(-1, 15)

    # (5/8)^15 * (3/5)^2 = 9*5^13/8^15.
    lhs = F(5, 8)**15 * F(3, 5)**2
    rhs = F(9 * 5**13, 8**15)
    assert lhs == rhs

    # e > 1+1+1/2+1/6 = 8/3, hence e^(-1) < 3/8.
    assert F(1) + F(1) + F(1, 2) + F(1, 6) == F(8, 3)

    print("PASS: q=6/5 mixed interpolation, tail exponent,")
    print("      strictness threshold, and exact rational constants.")


if __name__ == "__main__":
    main()
