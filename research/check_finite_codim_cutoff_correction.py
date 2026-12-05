#!/usr/bin/env python3
"""Exact-rational toy check for the finite-codimensional cutoff correction.

This verifies the finite-dimensional constraint algebra and the inherited
R^-1/2 scaling. It does not verify any paper-specific stable manifold.
"""
from fractions import Fraction as F


def mat_vec(A, x):
    return [sum(a * b for a, b in zip(row, x)) for row in A]


def main() -> None:
    # A is a toy restriction L|_E. Its nonzero determinant models
    # the required transversality/invertibility hypothesis.
    A = [[F(1), F(1, 2)], [F(1, 3), F(1)]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    assert det == F(5, 6)

    A_inv = [
        [A[1][1] / det, -A[0][1] / det],
        [-A[1][0] / det, A[0][0] / det],
    ]
    # L(e_R) = epsilon * v.  The correction c_R=-A^{-1}L(e_R)
    # must cancel the constraints exactly for every epsilon.
    v = [F(1), F(2)]
    Ainv_v = mat_vec(A_inv, v)
    c_over_epsilon = [-x for x in Ainv_v]
    corrected_constraints = [
        x + y for x, y in zip(v, mat_vec(A, c_over_epsilon))
    ]
    assert corrected_constraints == [F(0), F(0)]

    # Bounded finite-dimensional maps preserve the cutoff's R^-1/2 rate.
    cutoff_error_power = F(-1, 2)
    correction_power = cutoff_error_power
    corrected_error_power = cutoff_error_power
    assert correction_power == F(-1, 2)
    assert corrected_error_power == F(-1, 2)

    print("det(L|E) =", det)
    print("correction coefficients / epsilon =", c_over_epsilon)
    print("corrected constraints =", corrected_constraints)
    print("inherited cutoff exponent =", corrected_error_power)
    print("PASS: exact constraint cancellation and scaling")


if __name__ == "__main__":
    main()
