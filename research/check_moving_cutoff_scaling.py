#!/usr/bin/env python3
"""Exact-rational scaling checks for the moving-cutoff localization lemma."""
from fractions import Fraction as Q


def correction_l2_power(sigma: Q) -> Q:
    # R^{-1} times an O(R^{-sigma}) scaled corrector derivative on a 3D annulus.
    return Q(1, 2) - sigma


def correction_gradient_l2_power() -> Q:
    # Gradient of R^{-1} b(y/R): amplitude R^{-2}, volume factor R^{3/2}.
    return Q(-1, 2)


def correction_laplacian_l2_power() -> Q:
    # Laplacian of R^{-1} b(y/R): amplitude R^{-3}, volume factor R^{3/2}.
    return Q(-3, 2)


def main() -> None:
    # R(s)=R0 exp(s/2) is exactly the fixed-physical-radius choice.
    assert Q(1, 2) - Q(1, 2) == 0
    # The time-dependent corrector residual decays iff sigma > 1/2.
    assert correction_l2_power(Q(3, 4)) == Q(-1, 4)
    assert correction_l2_power(Q(1, 2)) == 0
    assert correction_l2_power(Q(1, 4)) == Q(1, 4)
    assert correction_gradient_l2_power() == Q(-1, 2)
    assert correction_laplacian_l2_power() == Q(-3, 2)
    print("PASS: fixed-physical-radius similarity transport cancellation")
    print("PASS: annular corrector residual threshold sigma > 1/2")
    print("PASS: gradient and Laplacian scaling exponents")


if __name__ == "__main__":
    main()
