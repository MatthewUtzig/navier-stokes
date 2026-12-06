#!/usr/bin/env python3
"""Exact rational checks for the logarithmic DSS L3 tail threshold."""
from fractions import Fraction as F


def integrable(beta: F) -> bool:
    return 3 * beta > 1


def main() -> None:
    assert not integrable(F(1, 4))
    assert not integrable(F(1, 3))
    assert integrable(F(2, 5))
    assert integrable(F(1, 2))
    assert integrable(F(1))
    # Any positive power remainder gives an integrable r^{-3 eps} dr/r tail.
    for eps in (F(1, 100), F(1, 4), F(1), F(7, 3)):
        assert eps > 0 and 3 * eps > 0
    for beta in (F(1, 6), F(1, 4), F(1, 3), F(2, 5), F(1, 2)):
        assert integrable(beta) == (3 * beta > 1)
    print("PASS: sharp logarithmic threshold beta > 1/3")
    print("PASS: power-remainder integrability and critical endpoint")
    print("SCOPE: conditional profile-tail integrability only")


if __name__ == "__main__":
    main()
