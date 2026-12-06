#!/usr/bin/env python3
"""Exact exponent checks for the Schatten-4/3 DSS monodromy estimate.

This checks ideal-exponent arithmetic and the balanced scaling only. It does
not prove the Sobolev singular-value estimate or certify a PDE profile.
"""
from fractions import Fraction as Q


def check() -> None:
    # H^1(B_1) -> L^2(B_1) has s_n = O(n^(-1/3)).
    # The S_4 sum is convergent because 4/3 > 1.
    assert Q(4, 3) > 1

    # Schatten Hölder: S_2 times S_4 is contained in S_(4/3).
    assert Q(1, 2) + Q(1, 4) == Q(3, 4)
    assert 1 / Q(3, 4) == Q(4, 3)

    # The S_(4/3) singular-value tail is O(N^(-3/4)).
    assert 1 / Q(4, 3) == Q(3, 4)

    # The HS lag integral remains epsilon^(-3/4).
    assert Q(-7, 4) + 1 == Q(-3, 4)

    # Balance R^(-1), epsilon^(1/2), and
    # R^(3/2) epsilon^(-3/4) N^(-3/4).
    r_exp = Q(3, 16)
    eps_exp = Q(-3, 8)
    n_exp = Q(1, 1)
    spatial_exp = -r_exp
    lag_exp = eps_exp / 2
    rank_exp = Q(3, 2) * r_exp - Q(3, 4) * eps_exp - Q(3, 4) * n_exp
    assert spatial_exp == lag_exp == rank_exp == Q(-3, 16)

    # General p>3: alpha=1/2+1/p, balanced decay alpha/4.
    p = Q(4)
    alpha = Q(1, 2) + 1 / p
    rate = alpha / 4
    assert rate == Q(3, 16)
    assert rate > Q(1, 8) > Q(1, 14)

    print("PASS: S_2 * S_4 -> S_(4/3)")
    print("PASS: S_(4/3) rank tail is N^(-3/4)")
    print("PASS: balanced cutoff/rank rate is N^(-3/16)")
    print("PASS: N^(-3/16) improves N^(-1/8) and N^(-1/14)")
    print("LIMIT: ideal-exponent arithmetic only; no PDE or certificate verified")


if __name__ == "__main__":
    check()
