#!/usr/bin/env python3
"""Regression checks for the Betchov-based L2 strain sharpening.

Exact rational matrix tests check the pointwise algebra. A manufactured
periodic Fourier field checks the integrated identities and norm relations.
The finite tests are diagnostics, not proofs of the continuum statements.
"""
from fractions import Fraction as F
import math
import random


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    return [
        [sum((a[i][k] * b[k][j] for k in range(3)), F(0))
         for j in range(3)]
        for i in range(3)
    ]


def trace(a):
    return sum((a[i][i] for i in range(3)), F(0))


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(3)] for i in range(3)]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]


def scale(a, c):
    return [[c * a[i][j] for j in range(3)] for i in range(3)]


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def matvec(a, x):
    return [sum((a[i][j] * x[j] for j in range(3)), F(0))
            for i in range(3)]


def frobenius_sq(a):
    return sum((x * x for row in a for x in row), F(0))


def check_exact_matrix_identities():
    rng = random.Random(20261205)
    matrices = [
        [[F(2), F(0), F(0)], [F(0), F(-1), F(0)], [F(0), F(0), F(-1)]],
        [[F(1), F(2), F(0)], [F(-3), F(-1), F(4)], [F(2), F(0), F(0)]],
        [[F(0), F(1), F(0)], [F(0), F(0), F(1)], [F(0), F(0), F(0)]],
    ]
    for _ in range(512):
        a = [[F(rng.randint(-7, 7)) for _ in range(3)] for _ in range(3)]
        a[2][2] = -(a[0][0] + a[1][1])
        matrices.append(a)

    for a in matrices:
        assert trace(a) == 0
        at = transpose(a)
        s = scale(add(a, at), F(1, 2))
        k = scale(sub(a, at), F(1, 2))
        omega = (a[2][1] - a[1][2],
                 a[0][2] - a[2][0],
                 a[1][0] - a[0][1])
        omega_sq = dot(omega, omega)
        k2 = matmul(k, k)
        expected_k2 = [
            [F(1, 4) * (omega[i] * omega[j]
                       - (omega_sq if i == j else F(0)))
             for j in range(3)]
            for i in range(3)
        ]
        assert k2 == expected_k2

        cubic = trace(matmul(at, matmul(a, a)))
        strain_cubic = trace(matmul(matmul(s, s), s))
        omega_s_omega = dot(omega, matvec(s, omega))
        assert cubic == strain_cubic - F(1, 4) * omega_s_omega

        strain_norm_sq = frobenius_sq(s)
        assert 6 * strain_cubic * strain_cubic <= strain_norm_sq ** 3

    equality = matrices[0]
    s = scale(add(equality, transpose(equality)), F(1, 2))
    strain_cubic = trace(matmul(matmul(s, s), s))
    strain_norm_sq = frobenius_sq(s)
    assert strain_cubic == 6 and strain_norm_sq == 6
    assert 6 * strain_cubic * strain_cubic == strain_norm_sq ** 3


def perpendicular(rng, wave):
    vector = [rng.uniform(-1.0, 1.0) for _ in range(3)]
    dot_kw = sum(wave[i] * vector[i] for i in range(3))
    norm_kw = sum(value * value for value in wave)
    return [vector[i] - dot_kw * wave[i] / norm_kw for i in range(3)]


def periodic_fourier_regression():
    rng = random.Random(20261205)
    n = 12
    modes = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0),
             (0, 1, 1), (1, 0, 1), (1, -1, 1)]
    terms = [(wave, perpendicular(rng, wave), perpendicular(rng, wave),
              rng.random() * 2 * math.pi) for wave in modes]

    sum_strain_cubic = 0.0
    sum_vorticity_stretch = 0.0
    sum_gradient_cubic = 0.0
    sum_grad_w_sq = 0.0
    sum_strain_sq = 0.0
    sum_grad_strain_sq = 0.0
    sum_laplacian_sq = 0.0

    for ix in range(n):
        for iy in range(n):
            for iz in range(n):
                point = (2 * math.pi * ix / n, 2 * math.pi * iy / n,
                         2 * math.pi * iz / n)
                a = [[0.0] * 3 for _ in range(3)]
                h = [[[0.0] * 3 for _ in range(3)] for _ in range(3)]
                lap = [0.0] * 3
                for wave, cosine_amp, sine_amp, phase in terms:
                    theta = sum(wave[j] * point[j] for j in range(3)) + phase
                    sn, cs = math.sin(theta), math.cos(theta)
                    wave_sq = sum(value * value for value in wave)
                    for i in range(3):
                        second_factor = -cosine_amp[i] * cs - sine_amp[i] * sn
                        lap[i] += second_factor * wave_sq
                        for j in range(3):
                            a[i][j] += (-cosine_amp[i] * sn
                                        + sine_amp[i] * cs) * wave[j]
                            for k in range(3):
                                h[i][j][k] += (second_factor
                                               * wave[j] * wave[k]

                                )
                s = [[0.5 * (a[i][j] + a[j][i]) for j in range(3)]
                     for i in range(3)]
                omega = [a[2][1] - a[1][2],
                         a[0][2] - a[2][0],
                         a[1][0] - a[0][1]]
                assert abs(sum(a[i][i] for i in range(3))) < 1e-10

                s2 = matmul(s, s)
                s3 = sum(s2[i][j] * s[j][i]
                         for i in range(3) for j in range(3))
                sw = [sum(s[i][j] * omega[j] for j in range(3))
                      for i in range(3)]
                wsw = sum(omega[i] * sw[i] for i in range(3))
                gradient_cubic = sum(
                    a[i][j] * a[i][k] * a[k][j]
                    for i in range(3) for j in range(3) for k in range(3)
                )
                sum_strain_cubic += s3
                sum_vorticity_stretch += wsw
                sum_gradient_cubic += gradient_cubic

                sum_grad_w_sq += sum(a[i][j] ** 2
                                     for i in range(3) for j in range(3))
                sum_strain_sq += sum(s[i][j] ** 2
                                     for i in range(3) for j in range(3))
                for k in range(3):
                    grad_s = [[0.5 * (h[i][j][k] + h[j][i][k])
                               for j in range(3)] for i in range(3)]
                    sum_grad_strain_sq += sum(
                        grad_s[i][j] ** 2 for i in range(3) for j in range(3)
                    )
                sum_laplacian_sq += sum(value * value for value in lap)

    count = n ** 3
    assert abs(sum_strain_cubic + 0.75 * sum_vorticity_stretch) / count < 1e-10
    assert abs(sum_gradient_cubic + sum_vorticity_stretch) / count < 1e-10
    assert abs(sum_strain_sq - 0.5 * sum_grad_w_sq) / count < 1e-10
    assert abs(sum_grad_strain_sq - 0.5 * sum_laplacian_sq) / count < 1e-10


def coefficient_regression():
    old_coefficient = 1 / math.sqrt(6)
    new_coefficient = 1 / (3 * math.sqrt(3))
    assert math.isclose(new_coefficient / old_coefficient,
                        math.sqrt(2) / 3, rel_tol=1e-15)
    assert math.isclose((3 * math.sqrt(3)) / math.sqrt(6),
                        3 / math.sqrt(2), rel_tol=1e-15)
    assert math.isclose(
        (4 / (3 * math.sqrt(6) * 2 ** 1.5)),
        1 / (3 * math.sqrt(3)), rel_tol=1e-15
    )


def main():
    check_exact_matrix_identities()
    periodic_fourier_regression()
    coefficient_regression()
    print("PASS: exact rational Betchov matrix decomposition")
    print("PASS: sharp trace-free strain cubic inequality and equality case")
    print("PASS: periodic Betchov identity and gradient contraction")
    print("PASS: exact strain norm relations on a Fourier regression field")
    print("PASS: sharpened coefficient and threshold-ratio arithmetic")


if __name__ == "__main__":
    main()
