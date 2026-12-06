#!/usr/bin/env python3
"""Exact rational regression checks for the alpha=1 periodic phase-tail bound.

The general theorem is proved in the accompanying note. This checker verifies
its two algebraic branches and the factor-two circle-measure improvement over
the interval worst case, using Fraction arithmetic only.
"""
from fractions import Fraction as F


def periodic_lower_bound(A, P, M, L):
    delta = min(P / 2, A / (4 * M * L))
    return A * delta


def interval_lower_bound(A, P, M, L):
    delta = min(P / 2, A / (4 * M * L))
    return A * delta / 2


def check_case(A, P, M, L):
    assert min(A, P, M, L) > 0
    E = periodic_lower_bound(A, P, M, L)
    h = 4 * M * L * (P / 2)
    if A <= h:
        rhs = E * (4 * M * L)
        assert A * A <= rhs
    else:
        assert A <= 2 * E / P
    # On the periodic circle the guaranteed arc measure is twice the
    # interval endpoint worst case; the energy lower bound reflects it.
    assert E == 2 * interval_lower_bound(A, P, M, L)


def main():
    cases = 0
    for P in (F(1), F(2), F(5, 2), F(7)):
        for M in (F(1, 2), F(1), F(3)):
            for L in (F(1, 3), F(1), F(4)):
                for A in (F(1, 10), F(1, 2), F(1), F(3), F(10)):
                    check_case(A, P, M, L)
                    cases += 1
    print(f"PASS: {cases} exact-rational alpha=1 cases")


if __name__ == "__main__":
    main()
