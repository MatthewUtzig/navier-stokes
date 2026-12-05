#!/usr/bin/env python3
"""Exact-rational regression checks for the near-saturation rigidity algebra."""
from fractions import Fraction as F


def phi_minus_one(t: F) -> F:
    return (t - 1) ** 2 * (3 * t ** 2 + 2 * t + 1) / (4 * t ** 3)


def main() -> None:
    samples = (F(1, 2), F(3, 4), F(1), F(5, 4), F(2), F(3))
    for t in samples:
        assert 3 * t ** 4 - 4 * t ** 3 + 1 == (
            (t - 1) ** 2 * (3 * t ** 2 + 2 * t + 1)
        )
        assert 3 * t ** 2 + 2 * t + 1 - 4 * t == (
            3 * (t - F(1, 3)) ** 2 + F(2, 3)
        )
        assert phi_minus_one(t) >= 0

    # Verify the implication phi-1 <= epsilon => reciprocal t interval.
    for epsilon_sqrt in (F(1, 10), F(1, 4), F(1, 2), F(3, 4)):
        epsilon = epsilon_sqrt ** 2
        for t in samples:
            if phi_minus_one(t) <= epsilon:
                assert F(1) / (F(1) + epsilon_sqrt) <= t
                assert t <= F(1) / (F(1) - epsilon_sqrt)

    # One-percent example: t in [10/11, 10/9], so D/G is
    # 3/(4*nu) times the fourth powers of these endpoints.
    lower_t = F(10, 11)
    upper_t = F(10, 9)
    assert lower_t < 1 < upper_t
    assert lower_t ** 4 < 1 < upper_t ** 4

    print("PASS: near-saturation factorization and exact ratio intervals")


if __name__ == "__main__":
    main()
