#!/usr/bin/env python3
"""Exact exponent checks for the endpoint Lorentz-Schatten monodromy rate.

This verifies ideal-exponent and balancing arithmetic only. It does not
prove the singular-value product inequality, validate a DSS profile, or
certify the missing numerical profile data.
"""
from fractions import Fraction as Q


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check() -> None:
    # Local H^1 -> L^2 embedding: s_n = O(n^(-1/3)), hence weak S_3.
    weak_s3_decay = Q(1, 3)
    require(weak_s3_decay == Q(1, 3), "weak-S3 decay exponent")

    # S_2 times weak S_3 gives S_(6/5,2):
    # 1/r = 1/2 + 1/3 = 5/6, so r = 6/5.
    inverse_r = Q(1, 2) + Q(1, 3)
    r = 1 / inverse_r
    require(inverse_r == Q(5, 6), "product reciprocal exponent")
    require(r == Q(6, 5), "Lorentz-Schatten p index")

    # Lorentz-Schatten S_(r,2) weight exponent is 2/r - 1 = 2/3.
    lorentz_weight = Q(2, 1) / r - 1
    require(lorentz_weight == Q(2, 3), "Lorentz weight exponent")

    # The product estimate's weight exactly cancels the weak-S3 factor:
    # n^(2/3) * (n^(-1/3))^2 = 1.
    require(lorentz_weight - 2 * weak_s3_decay == 0,
            "weak-S3 weight cancellation")

    # Monotone singular values in S_(6/5,2) imply an N^(-5/6) tail.
    rank_decay = inverse_r
    require(rank_decay == Q(5, 6), "rank-tail exponent")

    # Balance R^(-1), epsilon^(1/2), and
    # R^(3/2) epsilon^(-3/4) N^(-5/6).
    r_exp = rank_decay / 4
    eps_exp = 2 * r_exp
    spatial_exp = -r_exp
    lag_exp = -eps_exp / 2
    rank_exp = Q(3, 2) * r_exp + Q(3, 4) * eps_exp - rank_decay
    require(r_exp == Q(5, 24), "radius exponent")
    require(eps_exp == Q(5, 12), "short-lag exponent")
    require(spatial_exp == lag_exp == rank_exp == Q(-5, 24),
            "three balanced errors")

    # Strictly improves the preceding monodromy rates.
    require(Q(5, 24) > Q(3, 16) > Q(1, 8) > Q(1, 14),
            "comparison with previous rates")

    print("PASS: weak-S3 restriction exponent and S_(6/5,2) product exponent")
    print("PASS: Lorentz weight cancellation and N^(-5/6) rank tail")
    print("PASS: balanced cutoffs R=N^(5/24), epsilon=N^(-5/12)")
    print("PASS: final finite-rank rate N^(-5/24) improves N^(-3/16)")
    print("LIMIT: exact exponent arithmetic only; no PDE profile or certificate verified")


if __name__ == "__main__":
    check()
