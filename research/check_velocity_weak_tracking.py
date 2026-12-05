#!/usr/bin/env python3
"""Exact-rational checks for the velocity-only weak DSS tracking criterion."""
from fractions import Fraction as Q


def local_similarity_gradient_power(p: Q, dimension: int = 3) -> Q:
    return -Q(1) + Q(dimension, 2) / p


def smooth_extension_local_power(p: Q, dimension: int = 3) -> Q:
    return Q(dimension, 2) / p


def projection_lower_bound(A: Q, B: Q, defect_abs: Q) -> Q:
    assert A > 0 and B > 0 and defect_abs >= 0
    return (A - defect_abs) / B


def main() -> None:
    # Similarity lower bound versus the shrinking-ball upper bound for a C1 extension.
    for p in (Q(2), Q(3), Q(4), Q(6)):
        similarity = local_similarity_gradient_power(p)
        smooth = smooth_extension_local_power(p)
        assert similarity - smooth == -1
    assert local_similarity_gradient_power(Q(2)) == Q(-1, 4)
    assert smooth_extension_local_power(Q(2)) == Q(3, 4)

    # Weighted profile pairing: |d_n| <= A/2 gives a positive rescaled-gradient bound.
    for A, B in ((Q(1), Q(2)), (Q(3, 2), Q(5, 3)), (Q(7, 4), Q(3, 2))):
        for defect in (Q(0), A / 4, A / 2):
            lower = projection_lower_bound(A, B, defect)
            assert lower >= A / (2 * B)

    print("PASS: weighted projection bound and local blowup-vs-C1 scaling")


if __name__ == "__main__":
    main()
