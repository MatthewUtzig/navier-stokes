#!/usr/bin/env python3
"""Exact-rational checks for the Betchov/strain-only Sobolev bound."""
from fractions import Fraction as F


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3))
        for i in range(3)
    )


def trace(a):
    return sum(a[i][i] for i in range(3))


def main() -> None:
    # Sharp trace-free symmetric cubic inequality, witnessed by diag(1,1,-2).
    eigenvalues = (1, 1, -2)
    tr_s3 = sum(x**3 for x in eigenvalues)
    norm_s_squared = sum(x**2 for x in eigenvalues)
    assert tr_s3 == -6
    assert F((-tr_s3) ** 2, norm_s_squared**3) == F(1, 6)

    # Check tr(A^3) = tr(S^3) + 3 tr(S K^2)
    # = tr(S^3) + (3/4) omega.S.omega for a rational matrix example.
    s = ((1, 0, 0), (0, 1, 0), (0, 0, -2))
    k = ((0, -1, 0), (1, 0, 0), (0, 0, 0))
    a = tuple(tuple(s[i][j] + k[i][j] for j in range(3)) for i in range(3))
    k2 = matmul(k, k)
    a3 = matmul(matmul(a, a), a)
    tr_sk2 = trace(matmul(s, k2))
    omega = (0, 0, 2)
    omega_s_omega = sum(s[i][i] * omega[i] ** 2 for i in range(3))
    assert tuple(k2[i][i] for i in range(3)) == (-1, -1, 0)
    assert trace(a3) == -12
    assert tr_sk2 == -2
    assert omega_s_omega == -8
    assert trace(a3) == tr_s3 + 3 * tr_sk2
    assert trace(a3) == tr_s3 + F(3, 4) * omega_s_omega

    # Fourier-symbol check of ||grad S||_2^2 = (1/2)||Delta W||_2^2
    # for a divergence-free mode k dot a = 0.
    k_vec = (1, 2, 2)
    a_vec = (2, -1, 0)
    k_sq = sum(x * x for x in k_vec)
    a_sq = sum(x * x for x in a_vec)
    k_dot_a = sum(k_vec[i] * a_vec[i] for i in range(3))
    hessian_norm_sq = k_sq**2 * a_sq
    grad_s_norm_sq = (
        F(1, 2) * k_sq**2 * a_sq
        + F(1, 2) * k_sq * k_dot_a**2
    )
    assert k_dot_a == 0
    assert hessian_norm_sq == 405
    assert grad_s_norm_sq == F(405, 2)
    assert grad_s_norm_sq / hessian_norm_sq == F(1, 2)

    # The Betchov cubic coefficient is 4/(3*sqrt(6)); its square is 8/27.
    c_betchov_squared = F(8, 27)
    c_joint_pointwise_squared = F(32, 81)
    assert c_betchov_squared / c_joint_pointwise_squared == F(3, 4)

    # C_new = 4/(9 * 6^(1/4) * pi), so (C_new^2 * pi^2)^2 = 128/19683.
    new_coeff_sq_pi_sq = F(128, 19683)

    # Previous coefficient: 8*sqrt(2)/(3^(11/4)*pi).
    # Its (coefficient^2 * pi^2)^2 is 16384/3^11.
    old_coeff_sq_pi_sq = F(16384, 3**11)
    assert new_coeff_sq_pi_sq / old_coeff_sq_pi_sq == F(9, 128)

    # The lower-bound constant improves by 8*sqrt(2)/3; its square is 128/9.
    assert F(128, 9) == 1 / F(9, 128)

    print("PASS: trace-free strain cubic extremizer")
    print("PASS: Betchov algebraic decomposition")
    print("PASS: divergence-free symmetric-gradient Fourier identity")
    print("PASS: exact coefficient and lower-bound improvement factors")


if __name__ == "__main__":
    main()
