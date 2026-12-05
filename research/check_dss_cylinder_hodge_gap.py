#!/usr/bin/env python3
"""Exact-rational mode checks for the sharp 4/3 cylinder Hodge gap."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def poloidal_ratio(l: int, k2: F) -> F:
    a = l * (l + 1)
    return ((a + k2) ** 2 + k2) / (a + 1 + k2)


def factored_gap(l: int, k2: F) -> F:
    a = l * (l + 1)
    return (
        (a - 2) * (3 * a + 2) + (6 * a - 1) * k2 + 3 * k2**2
    ) / (3 * (a + 1 + k2))


def toroidal_ratio(l: int, k2: F) -> F:
    return F(l * (l + 1)) + k2


def main() -> None:
    frequencies_squared = tuple(F(j, 16) for j in range(0, 513))
    for l in range(1, 65):
        a = l * (l + 1)
        for k2 in frequencies_squared:
            ratio = poloidal_ratio(l, k2)
            require(ratio >= F(4, 3), "poloidal Hodge gap below 4/3")
            require(
                ratio - F(4, 3) == factored_gap(l, k2),
                "poloidal factorization mismatch",
            )
            require(factored_gap(l, k2) >= 0, "factored poloidal gap negative")
            require(
                ratio >= F(a * a, a + 1),
                "poloidal ratio below its zero-frequency minimum",
            )
            require(
                toroidal_ratio(l, k2) >= F(4, 3),
                "toroidal Hodge gap below 4/3",
            )
    require(
        poloidal_ratio(1, F(0)) == F(4, 3),
        "sharp l=1 zero-frequency equality missing",
    )
    print("cylinder Hodge mode inequalities: exact-rational checks passed")


if __name__ == "__main__":
    main()
