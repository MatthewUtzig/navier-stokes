#!/usr/bin/env python3
"""Exact-rational regression for the strict Hardy weighted-strain threshold.

Checks only the scalar envelope after the functional inequalities have been
proved. This is not a PDE or profile verifier.
"""
from fractions import Fraction as F


def lower_envelope(x: F) -> F:
    assert x > 0
    return F(1, 4) + max(x, F(1, 16) / x)


def check() -> None:
    assert lower_envelope(F(1, 4)) == F(1, 2)
    for x in (F(1, 100), F(1, 8), F(1, 3), F(1), F(16), F(100)):
        assert lower_envelope(x) > F(1, 2)
    for x in (F(1, 20), F(1, 4), F(1), F(7, 3)):
        assert lower_envelope(x) == lower_envelope(F(1, 16) / x)
    print("PASS: exact-rational strict Hardy envelope; minimum 1/2 only at x=1/4")


if __name__ == "__main__":
    check()
