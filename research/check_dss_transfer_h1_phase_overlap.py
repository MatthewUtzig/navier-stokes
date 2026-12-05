#!/usr/bin/env python3
"""Exact-rational checks for transfer-H1 to phase-overlap period budgets.

This checks only the geometric budget and bad-time algebra. It does not
certify a Sobolev constant, a transfer estimate, a DSS profile, or a PDE
solution.
"""
from fractions import Fraction as F


def period_budgets(a0: F, b0: F, q: F, n: int) -> tuple[F, F]:
    assert a0 >= 0 and b0 >= 0 and 0 < q < 1 and n >= 0
    return a0 * q**n, b0 * q**n


def bad_time_at_most_half(
    c_loc: F, a0: F, b0: F, q: F, eta: F, delta: F, n: int
) -> bool:
    """Check C_loc*sqrt(A_n B_n)/eta^2 <= delta/2 without floating point."""
    assert c_loc > 0 and eta > 0 and delta > 0
    assert a0 >= 0 and b0 >= 0 and 0 < q < 1 and n >= 0
    return 4 * c_loc**2 * a0 * b0 * q ** (2 * n) <= delta**2 * eta**4


def first_good_period(
    c_loc: F, a0: F, b0: F, q: F, eta: F, delta: F, limit: int = 10000
) -> int:
    for n in range(limit + 1):
        if bad_time_at_most_half(c_loc, a0, b0, q, eta, delta, n):
            return n
    raise AssertionError("no overlap witness within the exact search limit")


def geometric_sum_upper(a0: F, q: F, n: int) -> F:
    assert a0 >= 0 and 0 < q < 1 and n >= 0
    finite = sum((a0 * q**j for j in range(n + 1)), F(0))
    closed = a0 * (1 - q ** (n + 1)) / (1 - q)
    assert finite == closed
    assert finite <= a0 / (1 - q)
    return a0 / (1 - q)


def main() -> None:
    # Exact-rational fixtures. q is an upper bound for exp(-2*kappa*P).
    fixtures = [
        (F(3, 2), F(1, 100), F(1, 20), F(3, 4), F(1, 2), F(1, 10)),
        (F(7, 5), F(1, 10), F(1, 100), F(9, 10), F(2, 3), F(1, 20)),
        (F(1), F(1), F(1), F(1, 2), F(1), F(1, 5)),
    ]

    for c_loc, a0, b0, q, eta, delta in fixtures:
        n = first_good_period(c_loc, a0, b0, q, eta, delta)
        assert bad_time_at_most_half(c_loc, a0, b0, q, eta, delta, n)
        if n:
            assert not bad_time_at_most_half(
                c_loc, a0, b0, q, eta, delta, n - 1
            )
        an, bn = period_budgets(a0, b0, q, n)
        assert an <= a0 and bn <= b0
        assert geometric_sum_upper(a0, q, n) == a0 / (1 - q)
        assert geometric_sum_upper(b0, q, n) == b0 / (1 - q)

    # The bad-time upper bound decays by exactly q each period.
    c_loc, a0, b0, q, eta, delta = fixtures[0]
    n = first_good_period(c_loc, a0, b0, q, eta, delta)
    assert period_budgets(a0, b0, q, n + 1)[0] == (
        q * period_budgets(a0, b0, q, n)[0]
    )
    assert period_budgets(a0, b0, q, n + 1)[1] == (
        q * period_budgets(a0, b0, q, n)[1]
    )

    print("PASS: exact-rational transfer-H1 period budgets")
    print("PASS: geometric decay and finite total period budgets")
    print("PASS: bad-time set <= delta/2 for each fixture")
    print("Scope: scalar algebra only; no PDE/profile hypotheses certified.")


if __name__ == "__main__":
    main()

