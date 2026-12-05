#!/usr/bin/env python3
"""Exact-rational algebra regressions for the Betchov/strain GN audit.

These finite-dimensional tests do not replace the analytical proof or verify
the Sobolev inequality. They check tensor conventions, constants, and symbols.
"""
from fractions import Fraction as F
import random


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)]
        for i in range(3)
    ]


def trace(a):
    return sum(a[i][i] for i in range(3))


def cube_trace(a):
    return trace(matmul(matmul(a, a), a))


def frobenius_sq(a):
    return sum(a[i][j] ** 2 for i in range(3) for j in range(3))


def curl_from_gradient(a):
    # a[i][j] = partial_j u_i
    return [
        a[2][1] - a[1][2],
        a[0][2] - a[2][0],
        a[1][0] - a[0][1],
    ]


def quadratic_form(v, a):
    return sum(v[i] * a[i][j] * v[j] for i in range(3) for j in range(3))


def cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def matrix_regression(seed):
    rng = random.Random(seed)
    a = [
        [F(rng.randint(-8, 8), rng.randint(1, 11)) for _ in range(3)]
        for _ in range(3)
    ]
    # Enforce tr(A)=div(u)=0.
    a[2][2] = -a[0][0] - a[1][1]
    s = [
        [(a[i][j] + a[j][i]) / 2 for j in range(3)]
        for i in range(3)
    ]
    w = curl_from_gradient(a)

    # tr(A^3) = tr(S^3) + 3/4 omega.S.omega.
    lhs = cube_trace(a)
    rhs = cube_trace(s) + F(3, 4) * quadratic_form(w, s)
    assert lhs == rhs, (seed, lhs, rhs)

    # Sharp trace-free symmetric 3x3 cubic inequality:
    # 6 |tr(S^3)|^2 <= |S|_F^6.
    cubic_sq = cube_trace(s) ** 2
    assert 6 * cubic_sq <= frobenius_sq(s) ** 3, seed


def fourier_symbol_regression(seed):
    rng = random.Random(seed)
    xi = [F(rng.randint(-7, 7), rng.randint(1, 5)) for _ in range(3)]
    b = [F(rng.randint(-7, 7), rng.randint(1, 5)) for _ in range(3)]
    uhat = cross(xi, b)  # exact rational vector perpendicular to xi
    assert sum(xi[i] * uhat[i] for i in range(3)) == 0

    # Ignore the common factor i in the Fourier symbol of the strain.
    s_hat = [
        [(xi[i] * uhat[j] + uhat[i] * xi[j]) / 2 for j in range(3)]
        for i in range(3)
    ]
    xi_sq = sum(x * x for x in xi)
    u_sq = sum(x * x for x in uhat)
    s_sq = frobenius_sq(s_hat)

    # |sym(xi tensor uhat)|_F^2 = |xi|^2 |uhat|^2 / 2
    assert s_sq == F(1, 2) * xi_sq * u_sq, seed

    # Multiplying by |xi|^2 gives the grad(S) / Laplacian identity.
    assert xi_sq * s_sq == F(1, 2) * xi_sq**2 * u_sq, seed


def main():
    for seed in range(10_000):
        matrix_regression(seed)
    for seed in range(1_000):
        fourier_symbol_regression(seed)

    # The algebraic cubic constant is attained by eigenvalues (2,-1,-1).
    s = [[F(2), F(0), F(0)],
         [F(0), F(-1), F(0)],
         [F(0), F(0), F(-1)]]
    assert 6 * cube_trace(s) ** 2 == frobenius_sq(s) ** 3

    print(
        "PASS: 10000 exact-rational strain/decomposition checks; "
        "1000 divergence-free Fourier-symbol checks; "
        "sharp algebraic equality fixture"
    )


if __name__ == "__main__":
    main()
