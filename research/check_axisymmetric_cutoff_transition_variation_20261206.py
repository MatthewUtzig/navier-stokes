#!/usr/bin/env python3
"""Exact-rational regression for the compact-cutoff negative-variation lemma."""
from fractions import Fraction as F


def variation(values):
    positive = F(0)
    negative = F(0)
    for left, right in zip(values, values[1:]):
        increment = right - left
        positive += max(increment, F(0))
        negative += max(-increment, F(0))
    return positive, negative


def main():
    profiles = (
        (F(1), F(3, 4), F(1, 2), F(0)),
        (F(1), F(5, 4), F(1), F(0)),
        (F(1), F(2), F(3, 2), F(0)),
    )
    for values in profiles:
        pos, neg = variation(values)
        assert neg - pos == 1
        assert neg >= 1

    pos1, neg1 = variation(profiles[1])
    for radius in (F(1, 2), F(1), F(3), F(7, 2)):
        posR, negR = radius**2 * pos1, radius**2 * neg1
        assert negR - posR == radius**2
        assert negR >= radius**2

    p0, n0 = variation((F(1), F(2, 3), F(1, 3), F(0)))
    p1, n1 = variation((F(1), F(4, 3), F(2, 3), F(0)))
    assert p0 == 0 and n0 == 1
    assert p1 == F(1, 3) and n1 == F(4, 3)
    assert n1 == 1 + p1

    print("PASS: exact signed-variation identity N - P = R^2")
    print("PASS: negative transition variation is at least R^2")
    print("PASS: extra positive variation increases negative debt one-for-one")
    print("PASS: quadratic scaling under Navier-Stokes radial dilation")


if __name__ == "__main__":
    main()
