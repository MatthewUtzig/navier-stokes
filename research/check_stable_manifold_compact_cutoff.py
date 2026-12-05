#!/usr/bin/env python3
"""Exact-rational finite-dimensional correction checks.

This verifies the matrix algebra in the conditional IFT correction. It does
not verify existence or smoothness of a Navier-Stokes stable manifold.
"""
from fractions import Fraction as F


def mat_vec(a, x):
    return [sum((a[i][j] * x[j] for j in range(len(x))), F(0))
            for i in range(len(a))]


def inverse(a):
    n = len(a)
    aug = [[F(a[i][j]) for j in range(n)] +
           [F(int(i == j)) for j in range(n)] for i in range(n)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col] != 0), None)
        if pivot is None:
            raise ValueError("singular matrix")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [v / scale for v in aug[col]]
        for row in range(n):
            if row == col:
                continue
            factor = aug[row][col]
            aug[row] = [aug[row][j] - factor * aug[col][j]
                        for j in range(2 * n)]
    return [row[n:] for row in aug]


def check_correction_scaling() -> None:
    a = [
        [F(1), F(2), F(0)],
        [F(0), F(1), F(1)],
        [F(1), F(0), F(1)],
    ]
    b = [F(2), F(-1), F(3)]
    a_inv = inverse(a)
    for n in (10, 100, 1000):
        # R=n^2, so the cutoff residual is O(R^-1/2)=O(1/n).
        residual = [x / n for x in b]
        c = [-v for v in mat_vec(a_inv, residual)]
        assert mat_vec(a, c) == [-x for x in residual]
        # n*c is exactly independent of n.
        scaled = [n * x for x in c]
        assert scaled == mat_vec(a_inv, [-v for v in b])


def check_rank_is_essential() -> None:
    singular = [
        [F(1), F(2)],
        [F(2), F(4)],
    ]
    try:
        inverse(singular)
    except ValueError:
        return
    raise AssertionError("singular normal matrix must be rejected")


def main() -> None:
    check_correction_scaling()
    check_rank_is_essential()
    print("PASS: exact-rational correction solves A c_R = -F(W_R)")
    print("PASS: correction coefficients scale as O(R^-1/2)")
    print("PASS: singular compact-support normal matrix is rejected")


if __name__ == "__main__":
    main()
