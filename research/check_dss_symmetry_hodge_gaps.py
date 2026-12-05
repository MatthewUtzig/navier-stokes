#!/usr/bin/env python3
"""Exact-rational checks for parity-restricted cylinder Hodge gaps."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def poloidal(l: int, k2: F) -> F:
    a = l * (l + 1)
    return ((a + k2) ** 2 + k2) / (a + 1 + k2)


def toroidal(l: int, k2: F) -> F:
    return F(l * (l + 1)) + k2


def main() -> None:
    xs = tuple(F(j, 16) for j in range(0, 513))
    for l in range(1, 65):
        for x in xs:
            require(poloidal(l, x) >= F(4, 3), "unrestricted poloidal gap failed")
            require(toroidal(l, x) >= 2, "unrestricted toroidal gap below 2")

            # Odd Cartesian fields: even-l poloidal, odd-l toroidal.
            if l % 2 == 0:
                require(poloidal(l, x) >= 2, "odd-field even-l poloidal gap below 2")
            else:
                require(toroidal(l, x) >= 2, "odd-field odd-l toroidal gap below 2")

            # Odd, axisymmetric, no-swirl: only even-l poloidal.
            if l % 2 == 0:
                require(
                    poloidal(l, x) >= F(36, 7),
                    "odd axisymmetric no-swirl gap below 36/7",
                )

    require(toroidal(1, F(0)) == 2, "sharp odd-field equality missing")
    require(poloidal(2, F(0)) == F(36, 7), "sharp even-l poloidal equality missing")
    require(poloidal(3, F(0)) == F(144, 13), "l=3 zero-frequency value mismatch")
    print("symmetry-restricted Hodge gaps: exact-rational checks passed")


if __name__ == "__main__":
    main()
