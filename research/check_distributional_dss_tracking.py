#!/usr/bin/env python3
"""Exact-rational algebra checks for the distributional DSS tracking lemma.

These checks cover only scaling exponents and the projection inequality.
The Banach-Steinhaus/compact-orbit argument is proved in the accompanying note.
"""
from fractions import Fraction as Q


def local_gradient_power(p: Q, dimension: int = 3) -> Q:
    return -Q(1) + Q(dimension, 2) / p


def smooth_extension_power(p: Q, dimension: int = 3) -> Q:
    return Q(dimension, 2) / p


def projection_lower_bound(A: Q, B: Q, defect: Q) -> Q:
    assert A > 0 and B > 0 and abs(defect) <= A / 2
    return (A - abs(defect)) / B


def main() -> None:
    # For every finite p, singular similarity scaling beats a C1 shrinking-ball bound by tau^-1.
    for p in (Q(1), Q(2), Q(3), Q(4), Q(6), Q(12)):
        assert local_gradient_power(p) - smooth_extension_power(p) == -1
    assert local_gradient_power(Q(2)) == Q(-1, 4)
    assert smooth_extension_power(Q(2)) == Q(3, 4)

    # A defect of magnitude at most A/2 leaves a positive projection lower bound.
    for A, B in ((Q(1), Q(2)), (Q(3, 2), Q(5, 3)), (Q(7, 4), Q(3, 2))):
        for defect in (Q(0), A / 4, -A / 4, A / 2, -A / 2):
            assert projection_lower_bound(A, B, defect) >= A / (2 * B)

    print("PASS: exact similarity and C1-extension scaling")
    print("PASS: projection lower bound for signed defects")
    print("NOTE: functional-analytic compact-orbit proof is established in the research note")


if __name__ == "__main__":
    main()
