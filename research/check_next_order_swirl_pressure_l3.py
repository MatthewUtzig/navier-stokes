#!/usr/bin/env python3
"""Exact-rational check of the next-order l=3 pressure projection.

For the axisymmetric swirl tail and its forced degree -3 correction,
G4(c)=-8*(12*a^2*c^4 - 9*a^2*c^2 + 14*a*c^3
          - 10*a*c + 3*c^2 - 2).
The l=3 projection is 2*pi*integral_{-1}^1 G4(c) P3(c) dc
= -128*pi*a/5. This verifies the exact polynomial integration.
"""
from fractions import Fraction as F


def int_monomial(k: int) -> F:
    if k % 2:
        return F(0)
    return F(2, k + 1)


def g4_coefficients(alpha: F):
    # Ascending powers of c.
    return [
        F(16),
        F(80) * alpha,
        F(72) * alpha * alpha - F(24),
        -F(112) * alpha,
        -F(96) * alpha * alpha,
    ]


def p3_coefficients():
    # P3(c)=(5c^3-3c)/2.
    return [F(0), -F(3, 2), F(0), F(5, 2)]


def multiply(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def projection_over_pi(alpha: F) -> F:
    product = multiply(g4_coefficients(alpha), p3_coefficients())
    integral = sum(coef * int_monomial(k) for k, coef in enumerate(product))
    return 2 * integral


def main():
    for alpha in (F(-2), F(-1), F(-1, 3), F(0), F(1, 7), F(1), F(3)):
        observed = projection_over_pi(alpha)
        expected = -F(128, 5) * alpha
        assert observed == expected, (alpha, observed, expected)
        assert (observed == 0) == (alpha == 0)

    print("PASS: exact l=3 projection is -128*pi*alpha/5")
    print("PASS: next pressure Fredholm condition forces alpha=0 in this family")
    print("SCOPE: axisymmetric homogeneous-tail expansion only; no general profile conclusion")


if __name__ == "__main__":
    main()
