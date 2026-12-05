#!/usr/bin/env python3
"""Exact-rational checks for the p=2,3,4 strain-excess hierarchy."""
from fractions import Fraction as F


def moment_lower_bound(a: F, b: F, p: int, delta: F) -> F:
    """p(p-1) times the integrated lower bound."""
    if a <= 0 or b <= 0 or p < 2 or delta <= 0:
        raise ValueError("require a,b,delta>0 and integer p>=2")
    return p * a * delta ** (p - 1) - (p - 1) * b * delta**p


def main() -> None:
    for p in (2, 3, 4):
        for a, b in ((F(1), F(1)), (F(3, 2), F(2, 3)),
                     (F(7, 5), F(11, 7)), (F(9, 4), F(5, 3))):
            delta = a / b
            optimum = moment_lower_bound(a, b, p, delta)
            assert optimum == a**p / b ** (p - 1)
            # The stationary point is the global maximum on delta>0.
            for factor in (F(1, 4), F(1, 2), F(3, 4),
                           F(5, 4), F(2), F(4)):
                assert moment_lower_bound(a, b, p, delta * factor) <= optimum

        theta = F(3 * p, 2 * (p + 2))
        x_power = F(4 - p, 2)
        y_power = F(3 * p, 2)
        assert F(1, p + 2) == (1 - theta) / 2 + theta / 6
        assert x_power + y_power == p + 2
        assert x_power == (p + 2) * (1 - theta)
        assert y_power == (p + 2) * theta

    assert F(2) * F(2, 3) ** 2 == F(8, 9)
    print("PASS: p=2,3,4 moment optimization and Sobolev interpolation exponents")


if __name__ == "__main__":
    main()
