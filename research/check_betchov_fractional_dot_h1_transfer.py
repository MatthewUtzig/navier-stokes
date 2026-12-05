#!/usr/bin/env python3
"""Exact coefficient and scaling regressions for the conditional dot-H1 transfer."""
from fractions import Fraction as F


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def main():
    # (12 / 3^(1/4))^4 = 6912; after a factor-1/2 tracking loss:
    # (6 / 3^(1/4))^4 = 432.
    require(F(12**4, 3) == 6912, "profile floor coefficient")
    require(F(6**4, 3) == 432, "tracked physical floor coefficient")
    require(F(6912, 432) == 16, "halving amplitude divides fourth power by 16")
    # Similarity scaling: gradient contributes tau^-1, volume contributes
    # tau^(3/4) after taking the L2 square root, hence tau^-1/4.
    require(F(-1, 1) + F(3, 4) == F(-1, 4), "physical gradient exponent")
    print("PASS: profile and tracked dot-H1 coefficient powers")
    print("PASS: exact physical similarity-gradient exponent -1/4")


if __name__ == "__main__":
    main()
