#!/usr/bin/env python3
"""Exact algebraic regression checks for the DSS strain Sobolev obstruction.

This checks finite-dimensional identities and constant reductions only. It does
not prove the PDE integration-by-parts identities, Sobolev's theorem, or profile
existence.
"""
from fractions import Fraction as F
from itertools import product


def transpose(a):
    return [[a[j][i] for j in range(3)] for i in range(3)]


def matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)]
        for i in range(3)
    ]


def trace(a):
    return sum(a[i][i] for i in range(3))


def dot(a, b):
    return sum(a[i] * b[i] for i in range(3))


def check_betchov_matrix_decomposition():
    checked = 0
    # Every matrix in this grid is trace-free; all arithmetic is rational.
    for entries in product((-1, 0, 1), repeat=8):
        a = [
            [F(entries[0]), F(entries[1]), F(entries[2])],
            [F(entries[3]), F(entries[4]), F(entries[5])],
            [F(entries[6]), F(entries[7]), F(-entries[0] - entries[4])],
        ]
        s = [[(a[i][j] + a[j][i]) / 2 for j in range(3)] for i in range(3)]
        omega = (
            a[2][1] - a[1][2],
            a[0][2] - a[2][0],
            a[1][0] - a[0][1],
        )
        a2 = matmul(a, a)
        n = sum(
            a[k][j] * a[i][k] * a[i][j]
            for i, j, k in product(range(3), repeat=3)
        )
        trace_form = trace(matmul(transpose(a), a2))
        s3 = matmul(matmul(s, s), s)
        omega_s_omega = sum(
            omega[i] * s[i][j] * omega[j]
            for i, j in product(range(3), repeat=2)
        )
        assert n == trace_form
        assert n == trace(s3) - omega_s_omega / 4
        checked += 1
    return checked


def check_trace_free_cubic_factorization():
    for a, b in product(range(-5, 6), repeat=2):
        norm2 = 2 * (a * a + a * b + b * b)
        trace3 = -3 * a * b * (a + b)
        lhs = norm2**3 - 6 * trace3**2
        rhs = 2 * (a - b)**2 * (2 * a + b)**2 * (a + 2 * b)**2
        assert lhs == rhs
    # Eigenvalues (2,-1,-1) attain |tr(S^3)| = |S|^3/sqrt(6).
    norm2 = 6
    trace3 = 6
    assert norm2**3 == 6 * trace3**2


def check_single_mode_strain_norm_identities():
    checked = 0
    values = (-1, 0, 1)
    for k in product(values, repeat=3):
        if k == (0, 0, 0):
            continue
        for v in product(values, repeat=3):
            if dot(k, v) != 0:
                continue
            kk = dot(k, k)
            vv = dot(v, v)
            s = [[F(k[i] * v[j] + v[i] * k[j], 2) for j in range(3)]
                 for i in range(3)]
            s_norm2 = sum(s[i][j] ** 2 for i, j in product(range(3), repeat=2))
            assert s_norm2 == F(kk * vv, 2)
            grad_s_norm2 = kk * s_norm2
            hessian_v_norm2 = kk**2 * vv
            assert grad_s_norm2 == F(hessian_v_norm2, 2)
            checked += 1
    return checked


def check_constant_reductions_and_optimizer():
    # C_S = 2^(2/3)/(sqrt(3) pi^(2/3)), so C_S^6 pi^4 = 2^4/3^3.
    sobolev_sixth_times_pi4 = F(2**4, 3**3)
    assert sobolev_sixth_times_pi4 == F(16, 27)

    # C_0 = C_S^(3/2)/(3 sqrt(3)); (3 sqrt(3))^4 = 3^6.
    c0_fourth_times_pi4 = sobolev_sixth_times_pi4 / 3**6
    assert c0_fourth_times_pi4 == F(16, 3**9)

    # 4/(3 sqrt(6) 2^(3/2)) = 1/(3 sqrt(3)); verify by squaring.
    assert F(16, 9 * 6 * 8) == F(1, 27)

    # The minimizer satisfies 4 nu r^2 = 3 for any positive rational nu.
    nu = F(5, 7)
    r2 = F(3, 4) / nu
    assert 4 * nu * r2 == 3

    # (2 sqrt(2) / 3^(3/4))^4 = 2^6/3^3.
    minimum_coefficient_fourth = F(2**6, 3**3)
    assert minimum_coefficient_fourth == F(64, 27)

    # C_0 * (3 sqrt(6) pi) = (4/3)^(3/4), checked after fourth powers.
    threshold_fourth = 3**4 * 6**2
    assert c0_fourth_times_pi4 * threshold_fourth == minimum_coefficient_fourth


def main():
    matrix_cases = check_betchov_matrix_decomposition()
    check_trace_free_cubic_factorization()
    mode_cases = check_single_mode_strain_norm_identities()
    check_constant_reductions_and_optimizer()
    print(f"PASS: {matrix_cases} exact trace-free matrix identities")
    print("PASS: trace-free cubic factorization and sharp eigenvalue case")
    print(f"PASS: {mode_cases} divergence-free Fourier-mode norm identities")
    print("PASS: Sobolev/interpolation constants and peak optimizer reductions")
    print("LIMIT: algebraic regression only; no PDE profile or blow-up certified")


if __name__ == "__main__":
    main()
