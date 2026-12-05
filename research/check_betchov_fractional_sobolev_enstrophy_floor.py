#!/usr/bin/env python3
"""Exact-rational regressions for the Betchov fractional-Sobolev improvement.

No correctness-critical check uses Python's assert statement, so the suite
remains active under -O and -OO. These tests do not prove the analytic
fractional Sobolev theorem or any Navier-Stokes profile hypotheses.
"""
from fractions import Fraction as F
import random


def require(condition, message):
    if not condition:
        raise AssertionError(message)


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
    # a[i][j] = partial_j u_i.
    return [
        a[2][1] - a[1][2],
        a[0][2] - a[2][0],
        a[1][0] - a[0][1],
    ]


def cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def quadratic_form(v, a):
    return sum(v[i] * a[i][j] * v[j] for i in range(3) for j in range(3))


def check_fractional_extremizer_normalization():
    # g0=(1+|x|^2)^(-1):
    # int g0^3 = (pi^2)/4 and int g0 (-Delta)^(1/2) g0 = (pi^2)/2.
    # C_(3,1/2)^6 * pi^2 = I^2/E^3 = 1/2.
    integral_l3_cubed = F(1, 4)
    fractional_energy = F(1, 2)
    c6_pi2 = integral_l3_cubed**2 / fractional_energy**3
    require(c6_pi2 == F(1, 2), "fractional extremizer normalization")


def check_fractional_gn_coefficient():
    # New GN coefficient C_(3,1/2)^3 = 1/(sqrt(2)*pi).
    # Its square times pi^2 is 1/2. The old coefficient is
    # 2/(3^(3/4)*pi), whose squared coefficient times pi^2 is
    # 4/(3*sqrt(3)). Squaring the ratio removes sqrt(3).
    new_gn_sq_pi2 = F(1, 2)
    old_gn_sq_pi2_squared = F(16, 27)
    require(
        new_gn_sq_pi2**2 / old_gn_sq_pi2_squared == F(27, 64),
        "fractional GN coefficient improvement ratio",
    )


def check_betchov_cubic_coefficient():
    # New C=1/(3*sqrt(6)*pi): C^2*pi^2=1/54.
    new_sq_pi2 = F(1, 54)
    # Old C=2/(3^(9/4)*pi): (C^2*pi^2)^2=16/3^9.
    old_sq_pi2_squared = F(16, 3**9)
    require(
        new_sq_pi2**2 / old_sq_pi2_squared == F(27, 64),
        "Betchov cubic coefficient ratio",
    )


def check_peak_floor_coefficients():
    # New exact-profile floor: X_* >= 12/3^(1/4) * pi * nu^(3/4).
    # Its squared coefficient is 48*sqrt(3), fourth-power coefficient 6912.
    new_fourth_coefficient = 48**2 * 3
    require(new_fourth_coefficient == 6912, "new peak floor fourth power")
    require(
        F(new_fourth_coefficient, 2916) == F(64, 27),
        "exact peak floor improvement ratio",
    )
    # Residual-aware fourth-power coefficients: new 27648, old 11664.
    require(F(27648, 11664) == F(64, 27),
            "residual-aware peak floor improvement ratio")


def check_fourier_interpolation(seed):
    rng = random.Random(seed)
    weights = [F(rng.randint(1, 9), rng.randint(1, 7)) for _ in range(12)]
    radii = [F(rng.randint(1, 9)) for _ in range(12)]
    lhs = sum(weights[i] * radii[i] for i in range(12)) ** 2
    rhs = sum(weights) * sum(weights[i] * radii[i] ** 2 for i in range(12))
    require(lhs <= rhs, f"Fourier Cauchy interpolation seed={seed}")


def symmetric_tracefree(rng):
    a = F(rng.randint(-7, 7), rng.randint(1, 9))
    b = F(rng.randint(-7, 7), rng.randint(1, 9))
    d = F(rng.randint(-7, 7), rng.randint(1, 9))
    e = F(rng.randint(-7, 7), rng.randint(1, 9))
    f = F(rng.randint(-7, 7), rng.randint(1, 9))
    return (
        (a, d, e),
        (d, b, f),
        (e, f, -a-b),
    )


def check_kato_matrix(seed):
    rng = random.Random(seed)
    s = symmetric_tracefree(rng)
    norm_s_sq = frobenius_sq(s)
    if norm_s_sq == 0:
        return
    derivatives = [symmetric_tracefree(rng) for _ in range(3)]
    lhs = F(0)
    rhs = F(0)
    for ds in derivatives:
        inner = sum(s[i][j] * ds[i][j] for i in range(3) for j in range(3))
        lhs += inner**2
        rhs += frobenius_sq(ds)
    # |grad |S||^2 = sum_k <S,d_k S>^2/|S|^2 <= sum_k |d_k S|^2.
    require(lhs <= norm_s_sq * rhs, f"Kato matrix seed={seed}")


def check_tracefree_cubic(seed):
    rng = random.Random(seed)
    s = symmetric_tracefree(rng)
    tr_s3 = cube_trace(s)
    norm_sq = frobenius_sq(s)
    require(6 * tr_s3**2 <= norm_sq**3, f"tracefree cubic seed={seed}")


def check_weighted_amgm(seed):
    rng = random.Random(seed)
    nu = F(rng.randint(1, 20), rng.randint(1, 13))
    a = F(rng.randint(1, 20), rng.randint(1, 13))
    z = F(rng.randint(1, 20), rng.randint(1, 13))
    # (nu*z+a)^4 >= (4^4/3^3) (nu*z)^3 a.
    require(
        27 * (nu*z + a)**4 >= 256 * nu**3 * a * z**3,
        f"weighted AM-GM seed={seed}",
    )
    z_star = 3 * a / nu
    require(
        27 * (nu*z_star + a)**4 == 256 * nu**3 * a * z_star**3,
        f"AM-GM equality seed={seed}",
    )


def check_betchov_matrix(seed):
    rng = random.Random(seed)
    a = [
        [F(rng.randint(-8, 8), rng.randint(1, 11)) for _ in range(3)]
        for _ in range(3)
    ]
    a[2][2] = -a[0][0] - a[1][1]
    s = [
        [(a[i][j] + a[j][i]) / 2 for j in range(3)]
        for i in range(3)
    ]
    omega = curl_from_gradient(a)
    lhs = cube_trace(a)
    rhs = cube_trace(s) + F(3, 4) * quadratic_form(omega, s)
    require(lhs == rhs, f"Betchov algebra seed={seed}")
    require(
        6 * cube_trace(s)**2 <= frobenius_sq(s)**3,
        f"matrix cubic bound seed={seed}",
    )


def check_divergencefree_fourier_symbol(seed):
    rng = random.Random(seed)
    xi = [F(rng.randint(-7, 7), rng.randint(1, 5)) for _ in range(3)]
    b = [F(rng.randint(-7, 7), rng.randint(1, 5)) for _ in range(3)]
    uhat = cross(xi, b)
    require(sum(xi[i] * uhat[i] for i in range(3)) == 0,
            f"Fourier divergence seed={seed}")
    s_hat = [
        [(xi[i] * uhat[j] + uhat[i] * xi[j]) / 2 for j in range(3)]
        for i in range(3)
    ]
    xi_sq = sum(x*x for x in xi)
    u_sq = sum(x*x for x in uhat)
    require(
        frobenius_sq(s_hat) == F(1, 2) * xi_sq * u_sq,
        f"strain Fourier symbol seed={seed}",
    )
    require(
        xi_sq * frobenius_sq(s_hat) == F(1, 2) * xi_sq**2 * u_sq,
        f"gradient-strain Fourier symbol seed={seed}",
    )


def main():
    check_fractional_extremizer_normalization()
    check_fractional_gn_coefficient()
    check_betchov_cubic_coefficient()
    check_peak_floor_coefficients()

    for seed in range(2_000):
        check_fourier_interpolation(seed)
        check_kato_matrix(seed)
        check_tracefree_cubic(seed)
        check_weighted_amgm(seed)

    for seed in range(10_000):
        check_betchov_matrix(seed)
    for seed in range(1_000):
        check_divergencefree_fourier_symbol(seed)

    print("PASS: exact fractional extremizer normalization and coefficient")
    print("PASS: 2,000 Fourier-interpolation, Kato, cubic, and AM-GM fixtures")
    print("PASS: 10,000 Betchov matrix and 1,000 divergence-free Fourier fixtures")
    print("PASS: exact new/old cubic and peak-floor improvement ratios")


if __name__ == "__main__":
    main()
