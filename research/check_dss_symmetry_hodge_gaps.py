#!/usr/bin/env python3
"""Exact-rational checks for parity-restricted cylinder Hodge gaps."""
from fractions import Fraction as F


def poloidal(l: int, k2: F) -> F:
    a = l * (l + 1)
    return ((a + k2) ** 2 + k2) / (a + 1 + k2)


def toroidal(l: int, k2: F) -> F:
    return F(l * (l + 1)) + k2


def main() -> None:
    xs = (F(0), F(1, 100), F(1, 16), F(1, 4), F(1), F(4), F(25))
    for l in range(1, 16):
        for x in xs:
            assert poloidal(l, x) >= F(4, 3)
            assert toroidal(l, x) >= 2

            # Odd Cartesian fields: even-l poloidal, odd-l toroidal.
            if l % 2 == 0:
                assert poloidal(l, x) >= 2
            else:
                assert toroidal(l, x) >= 2

            # Odd, axisymmetric, no-swirl: only even-l poloidal.
            if l % 2 == 0:
                assert poloidal(l, x) >= F(36, 7)

    assert toroidal(1, F(0)) == 2
    assert poloidal(2, F(0)) == F(36, 7)
    assert poloidal(3, F(0)) == F(144, 13)
    print("symmetry-restricted Hodge gaps: exact-rational checks passed")


if __name__ == "__main__":
    main()
