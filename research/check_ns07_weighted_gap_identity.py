#!/usr/bin/env python3
"""Exact-rational checks for the NS-07 weighted similarity spectral-gap identity."""

from fractions import Fraction


def test_ground_state_potential_identity() -> None:
    # h(x) = (x^2 - 3x + 5) / (4(1+x)^2)
    #      = 11/144 + (5x - 13)^2 / (144(1+x)^2).
    # Verify the numerator identity coefficient by coefficient:
    # 36(x^2 - 3x + 5) = 11(1+x)^2 + (5x - 13)^2.
    lhs = (36, -108, 180)  # coefficients of x^2, x, 1
    rhs = (11 + 25, 22 - 130, 11 + 169)
    assert lhs == rhs


def test_exact_lower_bound_at_rational_points() -> None:
    samples = (
        Fraction(0),
        Fraction(1, 3),
        Fraction(1),
        Fraction(13, 5),
        Fraction(3),
        Fraction(10),
        Fraction(100),
    )
    for x in samples:
        h = (x * x - 3 * x + 5) / (4 * (1 + x) ** 2)
        square_form = Fraction(11, 144) + (5 * x - 13) ** 2 / (
            144 * (1 + x) ** 2
        )
        assert h == square_form
        assert h >= Fraction(11, 144)


if __name__ == "__main__":
    test_ground_state_potential_identity()
    test_exact_lower_bound_at_rational_points()
    print("PASS: exact coefficient identity and rational lower-bound vectors")
