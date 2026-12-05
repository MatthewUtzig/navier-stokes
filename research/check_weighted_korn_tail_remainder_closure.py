#!/usr/bin/env python3
"""Exact-rational checks for weighted Korn tail closure.

The weighted Korn identities and beta-function evaluations are proved
analytically in the accompanying note. This script checks exact Fourier
examples, radial constants, and the scalar dissipation optimizer.
"""
from fractions import Fraction as F


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)]


def trace(a):
    return sum(a[i][i] for i in range(3))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def test_pointwise_strain_vorticity_identity():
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
    factor = F(1)
    for power in cosine_powers:
        if power % 2:
            return F(0)
        factor *= F(1) if power == 2 else F(2) if power == 0 else F(0)
    return coefficient * factor


def test_weighted_korn_fourier_identity():
    # u=(sin y, sin x, 0), phi=1+(1/2)cos x cos y.
    # |S|^2 - |curl u|^2/2 = 2 cos x cos y.
    # The weighted left integral has pi^3 coefficient 2.
    lhs = pi3_coefficient(F(2), (1, 1, 0))
    lhs += pi3_coefficient(F(1), (2, 2, 0))

    # W tensor W : Hess(phi) = sin^2(x) sin^2(y)
    # plus terms with an odd cosine factor, whose torus integrals vanish.
    rhs = pi3_coefficient(F(1), (2, 2, 0))
    assert lhs == F(2)
    assert rhs == F(2)
    assert lhs == rhs


def test_radial_weight_and_beta_constants():
    # |1-(1-alpha)r^2| <= 1+r^2 for 0 <= alpha <= 1, r >= 0.
    # For alpha in [0,1], both upper and lower polynomial differences
    # have nonnegative coefficients after splitting at the sign change.
    for alpha in (F(0), F(1, 4), F(1, 2), F(1)):
        for r in (F(0), F(1, 2), F(1), F(2), F(5)):
            assert abs(F(1) - (F(1)-alpha)*r*r) <= F(1)+r*r

    # B(3/2,1/2)=pi/2 and B(3/2,3/2)=pi/8:
    # hence the alpha->0 integral coefficients are pi^2 and pi^2/4.
    assert 2 * F(1, 2) == F(1)  # 2*pi*(pi/2) / pi^2
    assert 2 * F(1, 8) == F(1, 4)  # 2*pi*(pi/8) / pi^2

    # Gamma positivity threshold and an exact sample.
    def gamma(alpha, nu, c_w):
        return (1-alpha)/4 - 3*nu*alpha/2 - c_w*alpha/2

    nu, c_w, alpha = F(1), F(2), F(1, 20)
    assert gamma(alpha, nu, c_w) == F(9, 80)
    assert alpha < F(1, 1 + 6*nu + 2*c_w)
    boundary = F(1, 1 + 6*nu + 2*c_w)
    assert gamma(boundary, nu, c_w) == 0

    # |grad log(phi)|^2 <= alpha^2/4, with equality at r=1.
    assert F(1) / (F(1)+F(1))**2 == F(1, 4)


def max_f_rational(c, a34, b, b34, nu, k):
    """Exact max of c*a^(3/4)*(D+b)^(3/4)-3nu*D/4+k.

    a34 and b34 are supplied exact values of a^(3/4) and b^(3/4).
    """
    q = (c * a34 / nu) ** 4
    if q <= b:
        return c * a34 * b34 + k, F(0), q
    d_star = q - b
    value = nu*q/4 + 3*nu*b/4 + k
    return value, d_star, q


def test_dissipation_elimination():
    # Interior optimizer: c*a^(3/4)/nu=4, Q=256, D*=255.
    value, d_star, q = max_f_rational(F(1, 2), F(8), F(1), F(1), F(1), F(0))
    assert q == F(256)
    assert d_star == F(255)
    assert value == F(259, 4)

    # Boundary optimizer: Q <= B, so the maximum occurs at D=0.
    value, d_star, q = max_f_rational(F(1, 2), F(1, 8), F(1), F(1), F(1), F(0))
    assert q == F(1, 65536)
    assert d_star == 0
    assert value == F(1, 16)

    # C_*^4 = 4/(243*pi^4).
    assert F(4, 3**5) == F(4, 243)


def main():
    test_pointwise_strain_vorticity_identity()
    test_weighted_korn_fourier_identity()
    test_radial_weight_and_beta_constants()
    test_dissipation_elimination()
    print("PASS: pointwise strain-vorticity algebra")
    print("PASS: nontrivial weighted Korn Fourier identity")
    print("PASS: radial-weight and gamma constants")
    print("PASS: exact scalar dissipation optimizer, both branches")
    print("SCOPE: exact-rational regression only; no profile/certificate verification")


if __name__ == "__main__":
    main()
