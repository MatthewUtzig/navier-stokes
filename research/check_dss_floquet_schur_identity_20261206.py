#!/usr/bin/env python3
"""Exact rational checks of the finite-dimensional Schur complement identity."""
from fractions import Fraction as F


def det2(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def inv2(m):
    d = det2(m)
    assert d != 0
    return [[m[1][1] / d, -m[0][1] / d],
            [-m[1][0] / d, m[0][0] / d]]


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(2)), F(0))
             for j in range(2)] for i in range(2)]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(2)] for i in range(2)]


def main():
    # A,B,C,F and D_N are 2x2 rational blocks. Choose E=D_N+F invertible.
    A = [[F(2), F(1, 3)], [F(1, 5), F(3)]]
    B = [[F(1, 7), F(1, 4)], [F(2, 9), F(1, 6)]]
    C = [[F(1, 8), F(1, 3)], [F(1, 5), F(1, 7)]]
    E = [[F(4), F(1, 2)], [F(1, 3), F(5)]]
    schur = sub(A, mm(mm(B, inv2(E)), C))
    block_det = det2(E) * det2(schur)
    # Compute determinant of the full 4x4 block matrix by exact elimination.
    M = [
        [A[0][0], A[0][1], B[0][0], B[0][1]],
        [A[1][0], A[1][1], B[1][0], B[1][1]],
        [C[0][0], C[0][1], E[0][0], E[0][1]],
        [C[1][0], C[1][1], E[1][0], E[1][1]],
    ]
    det = F(1)
    for i in range(4):
        pivot = next((r for r in range(i, 4) if M[r][i]), None)
        assert pivot is not None
        if pivot != i:
            M[i], M[pivot] = M[pivot], M[i]
            det = -det
        p = M[i][i]
        det *= p
        for r in range(i + 1, 4):
            factor = M[r][i] / p
            for c in range(i + 1, 4):
                M[r][c] -= factor * M[i][c]
    assert det == block_det
    assert det != 0 and det2(E) != 0 and det2(schur) != 0
    print("PASS: exact rational block determinant = det(E) det(A-B E^-1 C)")
    print("PASS: invertibility reduces to the resonant Schur complement when E is invertible")


if __name__ == "__main__":
    main()
