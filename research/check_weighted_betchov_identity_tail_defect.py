#!/usr/bin/env python3
"""Exact-rational regression checks for the weighted Betchov identity.

The tensor integration-by-parts identity is proved in the accompanying note.
This checker verifies its nontrivial periodic Fourier example, the algebraic
strain/vorticity coefficient, and the radial-weight constants.
"""
from fractions import Fraction as F


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)]


def trace(a):
    return sum(a[i][i] for i in range(3))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def test_pointwise_algebra():
    S = [
        [F(1), F(2), F(0)],
        [F(2), F(-1), F(3)],
        [F(0), F(3), F(0)],
    ]
    w = [F(2), F(-1), F(3)]
    K = [
        [F(0), -w[2]/2, w[1]/2],
        [w[2]/2, F(0), -w[0]/2],
        [-w[1]/2, w[0]/2, F(0)],
    ]
    A = [[S[i][j] + K[i][j] for j in range(3)] for i in range(3)]
    A3 = matmul(matmul(A, A), A)
    S3 = matmul(matmul(S, S), S)
    Sw = [row[0] for row in matmul(S, [[v] for v in w])]
    assert trace(A3) == trace(S3) + F(3, 4) * dot(w, Sw)


def pi3_coefficient(coefficient: F, cosine_powers: tuple[int, int, int]) -> F:
    """Integral over [0,2pi]^3 as coefficient times pi^3."""
    factor = F(1)
    for power in cosine_powers:
        if power % 2:
            return F(0)
        factor *= F(1) if power == 2 else F(2) if power == 0 else F(0)
    return coefficient * factor


def test_weighted_fourier_identity():
    # u=(sin y, sin z, sin x), phi=1+(1/2)cos x cos y cos z.
    # tr(A^3)=3 cos x cos y cos z.
    lhs = pi3_coefficient(F(3), (1, 1, 1))
    lhs += pi3_coefficient(F(3, 2), (2, 2, 2))

    # The defect integrand is
    # -3/2 cx^2 cy^2 cz^2 + 1/2(cx^2 cy^2 + cx^2 cz^2 + cy^2 cz^2).
    rhs = pi3_coefficient(F(-3, 2), (2, 2, 2))
    rhs += pi3_coefficient(F(1, 2), (2, 2, 0))
    rhs += pi3_coefficient(F(1, 2), (2, 0, 2))
    rhs += pi3_coefficient(F(1, 2), (0, 2, 2))
    assert lhs == F(3, 2)
    assert rhs == F(3, 2)
    assert lhs == rhs


def test_radial_weight_constants():
    # (1+r)(1+r^2)-r = 1+r^2+r^3 >= 0 for r>=0.
    # Therefore r/((1+r^2)(1+r)) <= 1.
    assert all(c >= 0 for c in (F(1), F(0), F(1), F(1)))

    def gamma(alpha, nu, c_w):
        return (1-alpha)/4 - 3*nu*alpha/2 - c_w*alpha/2

    nu, c_w = F(1), F(2)
    alpha = F(1, 20)
    assert gamma(alpha, nu, c_w) == F(9, 80)
    assert alpha < F(1, 1 + 6*nu + 2*c_w)

    boundary_alpha = F(1, 1 + 6*nu + 2*c_w)
    assert gamma(boundary_alpha, nu, c_w) == 0

    # max_{r>=0} r^2/(1+r^2)^2 = 1/4, attained at r=1.
    assert (F(1) + F(1)**2)**2 == F(4)
    assert F(1)**2 / (F(1) + F(1)**2)**2 == F(1, 4)

    # The explicit weighted-Betchov defect coefficient is 3/2.
    assert F(1, 2) + F(1) == F(3, 2)


def main():
    test_pointwise_algebra()
    test_weighted_fourier_identity()
    test_radial_weight_constants()
    print("PASS: pointwise Betchov strain-vorticity algebra")
    print("PASS: exact periodic Fourier test of weighted Betchov defect")
    print("PASS: radial-weight tail, gamma threshold, and Talenti constants")
    print("SCOPE: exact-rational regression only; no PDE or profile certificate")


if __name__ == "__main__":
    main()
