#!/usr/bin/env python3
"""Exact-rational regression for the quadratic Landau Hodge-defect bound."""
from fractions import Fraction as Q


def ell(n: int) -> Q:
    return Q(16, 2 * n + 1) + Q(32, 3)


def defect(n: int) -> Q:
    return Q(256, 45) * Q((n - 1) * (9 * n + 7), 2 * n + 1)


def convolution_direct(n: int) -> Q:
    return sum((ell(k) * ell(n - k) for k in range(1, n)), Q(0))


def check_convolution_and_gap(max_degree: int = 500) -> None:
    # H_n is updated incrementally, avoiding an O(N^2) Fraction workload.
    h = Q(0)
    for n in range(2, max_degree + 1):
        h += Q(1, 2 * n - 1)
        s_closed = Q(1024, 9) * (n - 1) + (Q(1024, 3) + Q(256, n + 1)) * h
        if n <= 100:
            assert convolution_direct(n) == s_closed
        gap = 9 * defect(n) - s_closed
        gap_formula = Q(256) * (
            Q((n - 1) * (41 * n + 43), 45 * (2 * n + 1))
            - (Q(4, 3) + Q(1, n + 1)) * h
        )
        assert gap == gap_formula
        if n == 2:
            assert gap == 0
        elif n == 3:
            assert gap == Q(5632, 105)
        else:
            assert gap > 0


def check_analytic_bound(max_degree: int = 500) -> None:
    h = Q(0)
    for n in range(2, max_degree + 1):
        h += Q(1, 2 * n - 1)
        if n >= 4:
            assert h < Q(n - 1, 3)
            lhs = Q(41 * n + 43, 45 * (2 * n + 1))
            rhs = Q(4 * n + 7, 9 * (n + 1))
            factored = Q((n - 2) * (n - 4), 45 * (2 * n + 1) * (n + 1))
            assert lhs - rhs == factored
            assert lhs >= rhs
    # The n=3 rational comparison is the one negative exceptional bound;
    # the exact coefficient gap is still strictly positive.
    assert Q(41 * 3 + 43, 45 * (2 * 3 + 1)) - Q(4 * 3 + 7, 9 * (3 + 1)) == Q(-1, 1260)
    assert Q(5632, 105) > 0


def check_series_samples() -> None:
    for x in (Q(1, 10), Q(1, 4), Q(1, 2), Q(3, 4), Q(9, 10)):
        nmax = 80
        kinetic = sum((ell(n) * x ** (2 * n) for n in range(1, nmax + 1)), Q(0))
        defect_sum = sum((defect(n) * x ** (2 * n) for n in range(2, 2 * nmax + 1)), Q(0))
        assert defect_sum > kinetic * kinetic / 9


def check_sharp_constant() -> None:
    assert defect(2) / ell(1) ** 2 == Q(1, 9)
    assert ell(1) == 16
    assert defect(2) == Q(256, 9)


def main() -> None:
    check_convolution_and_gap()
    check_analytic_bound()
    check_series_samples()
    check_sharp_constant()
    print("PASS: exact convolution identity and coefficientwise 9D >= L^2")
    print("PASS: strict harmonic bound for n >= 4; n=2,3 handled exactly")
    print("PASS: rational series samples satisfy D > L^2/9")
    print("PASS: sharp small-amplitude constant is 1/9")


if __name__ == "__main__":
    main()
