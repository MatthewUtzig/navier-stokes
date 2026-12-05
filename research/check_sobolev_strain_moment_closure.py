#!/usr/bin/env python3
"""Exact-rational algebra checks for the Sobolev strain-moment closure."""
from fractions import Fraction as F


def tracefree_lambda_square_bound(lam: F, other1: F, other2: F) -> bool:
    if lam + other1 + other2 != 0:
        raise ValueError("eigenvalues must be trace-free")
    norm_sq = lam * lam + other1 * other1 + other2 * other2
    return max(lam, F(0)) ** 2 <= F(2, 3) * norm_sq


def symmetric_skew_product_bound(s: F, k: F) -> bool:
    if s < 0 or k < 0:
        raise ValueError("squared norms must be nonnegative")
    return F(4, 3) * s * k <= F(1, 3) * (s + k) ** 2


def l4_interpolation_exponents() -> tuple[F, F]:
    """Return powers of L2 and L6 in ||f||4 <= ||f||2^a ||f||6^b."""
    # 1/4 = a/2 + b/6, a+b=1 gives a=1/4, b=3/4.
    return F(1, 4), F(3, 4)


def main() -> None:
    for lam in (F(1), F(2), F(5, 3), F(7, 4)):
        # Extremal trace-free pair: the other two eigenvalues are -lam/2.
        assert tracefree_lambda_square_bound(lam, -lam / 2, -lam / 2)
    assert tracefree_lambda_square_bound(F(0), F(1), F(-1))
    assert tracefree_lambda_square_bound(F(-2), F(1), F(1))

    # The product bound is sharp at s=k and remains valid at the axes.
    for s, k in (
        (F(0), F(1)),
        (F(1), F(0)),
        (F(1), F(1)),
        (F(3, 2), F(2, 3)),
        (F(7, 5), F(11, 7)),
    ):
        assert symmetric_skew_product_bound(s, k)
    assert F(4, 3) * 1 * 1 == F(1, 3) * (1 + 1) ** 2

    a, b = l4_interpolation_exponents()
    assert a == F(1, 4) and b == F(3, 4)
    assert a + b == 1
    assert a / 2 + b / 6 == F(1, 4)

    # Exact algebra for C_S^3 / 3 = 4 / (9 sqrt(3) pi^2).
    # Squaring both positive coefficients removes the radicals.
    assert F(4, 9) ** 2 / 3 == F(16, 243)

    print("PASS: trace-free strain, symmetric/skew product, and L4 interpolation checks")


if __name__ == "__main__":
    main()
