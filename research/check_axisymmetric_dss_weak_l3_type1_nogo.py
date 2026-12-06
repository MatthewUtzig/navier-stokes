#!/usr/bin/env python3
"""Exact exponent and sequence checks for the axisymmetric DSS weak-L3 no-go."""
from fractions import Fraction


def weak_l3_scaling_exponent() -> Fraction:
    # Amplitude contributes tau^(-1/2); volume^(1/3) contributes
    # (tau^(3/2))^(1/3). Their exponents cancel exactly.
    return Fraction(-1, 2) + Fraction(3, 2) * Fraction(1, 3)


def main() -> None:
    assert weak_l3_scaling_exponent() == 0
    for q in (Fraction(1, 2), Fraction(2, 3), Fraction(9, 10)):
        assert 0 < q < 1
        times = [1 - q**n for n in range(1, 12)]
        assert all(times[i] < times[i + 1] for i in range(len(times) - 1))
        assert all(times[i] < 1 for i in range(len(times)))
    print("PASS: exact weak-L3 scaling exponent is zero")
    print("PASS: rational DSS time sequences increase strictly to T")
    print("SCOPE: scaling and sequence algebra only; PDE theorem hypotheses remain analytic")


if __name__ == "__main__":
    main()
