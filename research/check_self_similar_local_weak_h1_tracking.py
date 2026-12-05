#!/usr/bin/env python3
"""Exact-rational checks for the local weak-H1 DSS tracking criterion."""
from fractions import Fraction as Q


def similarity_gradient_lp_power(p: Q) -> Q:
    return -Q(1) + Q(3, 2) / p


def smooth_extension_local_lp_power(p: Q) -> Q:
    return Q(3, 2) / p


def projection_lower_bound(c0: Q, defect_abs: Q) -> Q:
    """Cauchy lower bound when |<grad E, Phi>| <= defect_abs."""
    assert c0 > 0 and defect_abs >= 0
    return (c0 * c0 - defect_abs) / c0


def main() -> None:
    # Similarity gradient scaling versus a bounded gradient on a shrinking ball.
    for p in (Q(2), Q(3), Q(4), Q(6)):
        similarity = similarity_gradient_lp_power(p)
        smooth = smooth_extension_local_lp_power(p)
        assert similarity - smooth == -1
    assert similarity_gradient_lp_power(Q(2)) == Q(-1, 4)
    assert smooth_extension_local_lp_power(Q(2)) == Q(3, 4)

    # The profile-aligned pairing defect yields a uniform positive lower bound.
    for c0 in (Q(1, 3), Q(1), Q(7, 2)):
        defect = c0 * c0 / 2
        assert projection_lower_bound(c0, defect) == c0 / 2
        for smaller in (Q(0), defect / 2):
            assert projection_lower_bound(c0, smaller) >= c0 / 2

    print("PASS: local scaling exponents and profile-aligned weak-tracking bound")


if __name__ == "__main__":
    main()
