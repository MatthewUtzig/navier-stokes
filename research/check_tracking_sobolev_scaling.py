#!/usr/bin/env python3
"""Exact-rational scaling check for the divergence-free H2 counterexample."""
from fractions import Fraction as F


def l2_derivative_exponent(k: int) -> F:
    if not 0 <= k <= 2:
        raise ValueError("this check covers derivative orders 0, 1, 2")
    # E_eps = eps^(3/4) v(x/eps) in three dimensions:
    # L2(D^k E_eps) scales as eps^(3/4 + 3/2 - k).
    return F(3, 4) + F(3, 2) - k


def gradient_sup_exponent() -> F:
    # One spatial derivative contributes eps^(-1).
    return F(3, 4) - 1


def main() -> None:
    assert l2_derivative_exponent(0) == F(9, 4)
    assert l2_derivative_exponent(1) == F(5, 4)
    assert l2_derivative_exponent(2) == F(1, 4)
    assert all(l2_derivative_exponent(k) > 0 for k in (0, 1, 2))
    assert gradient_sup_exponent() == F(-1, 4)
    assert gradient_sup_exponent() < 0
    # Thus H2 tends to zero while the gradient sup diverges.
    print("PASS: H2 norm exponent +1/4; gradient-sup exponent -1/4")


if __name__ == "__main__":
    main()
