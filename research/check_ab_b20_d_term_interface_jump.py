#!/usr/bin/env python3
"""Exact one-sided derivative jump for D=1/2+|z|/(4*sqrt(r^2+z^2))."""
from fractions import Fraction


def d_normal_derivative_jump(r: Fraction) -> Fraction:
    assert r > 0
    right = Fraction(1, 4) / r
    left = -Fraction(1, 4) / r
    return right - left


def main() -> None:
    for r in (Fraction(1), Fraction(2), Fraction(3, 2), Fraction(7, 5)):
        assert d_normal_derivative_jump(r) == Fraction(1, 2) / r
    print("PASS: exact D-term normal derivative jump is 1/(2r)")
    print("SCOPE: local interface derivative only; not the full B.20 test")


if __name__ == "__main__":
    main()
