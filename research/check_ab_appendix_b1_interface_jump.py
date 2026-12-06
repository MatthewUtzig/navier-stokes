#!/usr/bin/env python3
"""Exact jump check for the local |z| interface model in Appendix B.1."""
from fractions import Fraction


def normal_derivative_jump(c: Fraction, p: Fraction) -> Fraction:
    assert c > 0 and p > 0
    left_derivative = -c * p
    right_derivative = c * p
    return right_derivative - left_derivative


def main() -> None:
    for c in (Fraction(1), Fraction(2, 3), Fraction(7, 5)):
        for p in (Fraction(1, 10), Fraction(1), Fraction(3, 2)):
            jump = normal_derivative_jump(c, p)
            assert jump == 2 * c * p
            assert jump > 0
    print("PASS: d/dz(c P |z|) has exact jump 2 c P at z=0")
    print("SCOPE: local distributional interface term only; not a replay of the full B.20 counterexample")


if __name__ == "__main__":
    main()
