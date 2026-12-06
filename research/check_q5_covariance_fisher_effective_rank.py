#!/usr/bin/env python3
"""Exact-rational checks for the Q5 q^4 covariance Fisher absorption."""

from fractions import Fraction as F


def effective_rank(lambdas):
    assert lambdas and all(x > 0 for x in lambdas)
    return sum(lambdas, F(0)) ** 2 / sum((x * x for x in lambdas), F(0))


def viscous_factor(lambdas, p=4):
    return F(2) - F(p - 1, p) * effective_rank(lambdas)


def main():
    iso = (F(1),) * 5
    above = (F(1), F(1), F(1, 9), F(1, 9), F(1, 9))
    below = (F(1), F(1), F(1, 10), F(1, 10), F(1, 10))

    assert effective_rank(iso) == 5
    assert viscous_factor(iso) == F(-7, 4)

    assert effective_rank(above) == F(147, 55)
    assert effective_rank(above) > F(8, 3)
    assert viscous_factor(above) == F(-1, 220)

    assert effective_rank(below) == F(529, 203)
    assert effective_rank(below) < F(8, 3)
    assert viscous_factor(below) == F(37, 812)

    # The threshold is 2p/(p-1) in dimension d; it is feasible iff d
    # is at least that large. The Q5 q^4 specialization has p=4,d=5.
    assert F(2 * 4, 4 - 1) == F(8, 3) < 5
    assert F(2 * 5, 5 - 1) == F(5, 2) < 5

    # Gaussian sanity check: if S has eigenvalues sigma_i=lambda_i^-2,
    # then J_S=(d+2)*sum(lambda_i^2), while the Fisher lower bound is
    # (sum(lambda_i))^2. Cauchy gives the required exact inequality.
    d = 5
    for lam in (iso, above, below, (F(3, 2), F(2, 3), F(4, 5), F(5, 4), F(7, 6))):
        gaussian_j = F(d + 2) * sum((x * x for x in lam), F(0))
        fisher_floor = sum(lam, F(0)) ** 2
        assert gaussian_j >= fisher_floor

    print("PASS: Q5 q^4 covariance effective-rank Fisher constants")


if __name__ == "__main__":
    main()
