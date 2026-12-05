#!/usr/bin/env python3
"""Exact rational checks for the DSS vorticity-tail radius bound."""
from fractions import Fraction

F = Fraction


def tail_factor(radius: Fraction) -> Fraction:
    u = 1 + radius
    return 1 / u - 1 / (u * u) + 1 / (3 * u * u * u)


def main():
    for radius in (F(0), F(1, 2), F(1), F(2), F(10), F(100)):
        u = 1 + radius
        tail = tail_factor(radius)
        derivative = -1 / (u * u) + 2 / (u * u * u) - 1 / (u * u * u * u)
        expected_derivative = -(radius * radius) / (u * u * u * u)
        assert derivative == expected_derivative
        assert 0 < tail <= 1 / u
    for q in (F(1, 10), F(1), F(3, 2), F(10), F(100)):
        radius = max(F(0), q - 1)
        assert 1 + radius >= q
    print("PASS: exact antiderivative for integral_R^infinity r^2/(1+r)^4 dr")
    print("PASS: tail factor is positive, decreasing, and bounded by 1/(1+R)")
    print("PASS: explicit radius R=max(0, 8*pi*C_omega^2/B - 1) enforces the half-tail condition")
    print("SCOPE: tail algebra only; the profile decay constant and period enstrophy require certified inputs")


if __name__ == "__main__":
    main()
