#!/usr/bin/env python3
"""Regression checks for the mixed-supremum interpolation family."""
from fractions import Fraction as F
import math


def bound_factor(a: F, nu: F) -> float:
    # Cf^{-1} * (nu*r + 1/4) * r^{-c} at the exact minimizer.
    c = (1 + 2 * a) / 4
    r = (1 + 2 * a) / (4 * nu * (3 - 2 * a))
    return 3 * math.sqrt(6) * math.pi * float(nu * r + F(1, 4)) * float(r) ** (-float(c))


def closed_factor(a: F, nu: F) -> float:
    c = (1 + 2 * a) / 4
    return (
        3 * math.sqrt(6) * math.pi
        / float(3 - 2 * a)
        * float(4 * nu * (3 - 2 * a) / (1 + 2 * a)) ** float(c)
    )


def main():
    for nu in (F(1, 7), F(1, 1), F(7, 5), F(11, 3)):
        for j in range(101):
            a = F(j, 100)
            c = (1 + 2 * a) / 4
            rstar = (1 + 2 * a) / (4 * nu * (3 - 2 * a))
            assert F(1, 4) + nu * rstar == F(1, 1) / (3 - 2 * a)
            # F'(r*)=0 in exact rational arithmetic.
            assert nu * (1 - c) * rstar == c / 4
            assert math.isclose(bound_factor(a, nu), closed_factor(a, nu),
                                rel_tol=2e-14, abs_tol=0.0)

    nu = F(7, 5)
    assert math.isclose(closed_factor(F(1), nu),
                        12 / (3 ** 0.25) * math.pi * float(nu) ** 0.75,
                        rel_tol=2e-14)
    assert math.isclose(closed_factor(F(0), nu),
                        6 / (3 ** 0.25) * math.pi * float(nu) ** 0.25,
                        rel_tol=2e-14)
    print("PASS: 404 exact rational stationary-point checks")
    print("PASS: closed-form mixed-supremum bound agrees with minimized expression")
    print("PASS: both endpoints reduce to the established X* and Y* floors")


if __name__ == "__main__":
    main()
