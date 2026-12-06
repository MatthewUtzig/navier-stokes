#!/usr/bin/env python3
"""Exact rational regression for the compact radial-weight sign obstruction."""
from fractions import Fraction as F


def psi_prime(r):
    return (r - 1) * (2 - r) * (-5 * r * r + 9 * r - 2)


def q(r):
    return -5 * r * r + 9 * r - 2


def q_prime(r):
    return -10 * r + 9


def main():
    left, right = F(9, 5), F(19, 10)
    assert left < right < 2
    assert q(left) == -2
    assert q_prime(left) < 0
    # q' is decreasing, hence q is strictly decreasing on [left,right].
    assert q_prime(right) < q_prime(left) < 0
    assert q(right) < q(left) < 0

    # The remaining factors are positive throughout the open interval.
    assert left - 1 > 0 and 2 - right > 0
    assert psi_prime(left) < 0
    assert psi_prime(right) < 0
    assert psi_prime(F(37, 20)) < 0

    # Compact nonnegative nonzero psi has zero total derivative integral;
    # therefore its derivative must have both signs.
    # The explicit interval above supplies the negative region.
    print("PASS: exact rational witness interval has (r*phi)' < 0")


if __name__ == "__main__":
    main()
