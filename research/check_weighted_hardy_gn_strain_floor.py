#!/usr/bin/env python3
"""Exact-rational regressions for the radial weighted-GN strain floor.

This checks algebraic constants used in the accompanying analytic proof.
It is not a proof of the PDE enstrophy identity or profile existence.
"""
from fractions import Fraction as F
from math import isqrt


def h_prime_direct(r: F) -> F:
    return F(6, 25) * r - r * r / (1 + r) ** 2


def h_prime_factored(r: F) -> F:
    return r * (3 * r - 2) * (2 * r - 3) / (25 * (1 + r) ** 2)


def main() -> None:
    # Exact derivative factorization for h(r)=3r^2/25-J(r).
    sample_radii = (
        F(0), F(1, 10), F(1, 2), F(2, 3), F(1),
        F(3, 2), F(2), F(10),
    )
    for r in sample_radii:
        assert h_prime_direct(r) == h_prime_factored(r)
        if r < F(2, 3) or r > F(3, 2):
            assert h_prime_factored(r) >= 0
        elif F(2, 3) < r < F(3, 2):
            assert h_prime_factored(r) <= 0

    # Positive atanh series: log(5/2) > 2*(3/7 + 9/343 + 243/84035).
    log_lower = 2 * (F(3, 7) + F(9, 343) + F(243, 84035))
    assert log_lower == F(76926, 84035)
    gap = 2 * log_lower - F(183, 100)
    assert gap == F(1359, 1680700)
    assert gap > 0

    # The explicit radial-divergence bound M_w <= 3/25 gives 2 M_w <= 6/25.
    weighted_gn_constant = 2 * F(3, 25)
    assert weighted_gn_constant == F(6, 25)

    # Check the AM-GM minimizer of 1/(4x) + nu*x for square integer nu.
    for nu in (1, 4, 9, 16, 25):
        root = isqrt(nu)
        assert root * root == nu
        x = F(1, 2 * root)
        minimized = 1 / (4 * x) + nu * x
        assert minimized == root
        threshold = F(25, 6) * root
        assert threshold * weighted_gn_constant == root

    assert F(25, 6) / F(1, 2) == F(25, 3)
    print("PASS: exact derivative factorization and sign intervals")
    print("PASS: rational logarithmic lower bound at r=3/2")
    print("PASS: weighted-GN constant 6/25")
    print("PASS: AM-GM strain floor (25/6)*sqrt(nu)")
    print("SCOPE: algebraic regression only; no profile or blow-up certified")


if __name__ == "__main__":
    main()
