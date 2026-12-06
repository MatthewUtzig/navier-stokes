#!/usr/bin/env python3
"""Exact-rational checks for the integrated NS-07-S7 residual constants."""
from fractions import Fraction as Q


def main() -> None:
    # Laplace moments for exp(-3s/4) and exp(-3s/2).
    assert Q(1) / Q(3, 4) == Q(4, 3)
    assert Q(1) / Q(3, 4) ** 2 / 2 == Q(8, 9)
    assert Q(1) / Q(3, 2) == Q(2, 3)
    assert Q(1) / Q(3, 2) ** 2 == Q(4, 9)
    assert 2 / Q(3, 2) ** 3 / 4 == Q(4, 27)

    # L1 coefficient of the logarithmic term.
    for a in (Q(1), Q(3, 2), Q(2), Q(10)):
        l1 = Q(4, 3) * a + Q(8, 9)
        assert l1 > 0

    # L2 squared coefficient for exp(-3s/4)(a+s/2).
    for a in (Q(1), Q(3, 2), Q(2), Q(10)):
        l2_sq = Q(2, 3) * a * a + Q(4, 9) * a + Q(4, 27)
        assert l2_sq > 0

    # The leading shell term has L1 and L2 integrals 4 and sqrt(2).
    assert 1 / Q(1, 4) == Q(4)
    assert 1 / Q(1, 2) == Q(2)

    print("PASS: exact L1 Laplace moments and integrated log coefficient")
    print("PASS: exact L2 squared coefficient")
    print("PASS: dominant R_p^(-1/2) term is integrable in s")
    print("SCOPE: time integration only; full perturbation forcing remains open")


if __name__ == "__main__":
    main()
