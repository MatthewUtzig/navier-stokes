#!/usr/bin/env python3
"""Exact small-matrix checks for the DSS Woodbury resolvent identities.

This is an algebraic smoke test only. It does not verify an infinite-dimensional
operator, interval enclosure, profile certificate, or Navier-Stokes blow-up.
"""
from fractions import Fraction as Q


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def inv2(a):
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    require(det != 0, "2x2 inverse requires nonzero determinant")
    return [[a[1][1] / det, -a[0][1] / det],
            [-a[1][0] / det, a[0][0] / det]]


def gram_matrix(a):
    return matmul(transpose(a), a)


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def require(condition: bool, message: str) -> None:
    """Optimization-safe assertion for proof-check scripts."""
    if not condition:
        raise AssertionError(message)


def check() -> None:
    # A diagonal free operator with ||F||=q=1/4, and a rank-one G=UV^T.
    f = [[Q(1, 4), Q(0)], [Q(0), Q(1, 5)]]
    u = [[Q(1, 10)], [Q(1, 20)]]
    v = [[Q(1, 5)], [-Q(1, 10)]]
    z = Q(2)
    q = Q(1, 4)
    identity = [[Q(1), Q(0)], [Q(0), Q(1)]]

    g = matmul(u, transpose(v))
    a = sub(sub(scale(z, identity), f), g)
    direct_resolvent = inv2(a)

    # Exact free resolvent and the one-by-one Woodbury matrix Q_N(z).
    rf = [[1 / (z - f[0][0]), Q(0)],
          [Q(0), 1 / (z - f[1][1])]]
    qmat = sub([[Q(1)]], matmul(matmul(transpose(v), rf), u))
    require(qmat[0][0] != 0, "Woodbury matrix is invertible")
    woodbury = add(
        rf,
        scale(1 / qmat[0][0],
              matmul(matmul(matmul(rf, u), transpose(v)), rf))
    )
    require(direct_resolvent == woodbury, "exact Woodbury identity")

    # Geometric Neumann remainder for R_F,m.
    m = 4
    rfm_diag = []
    for eigenvalue in (f[0][0], f[1][1]):
        rfm_diag.append(sum((eigenvalue ** k) / (z ** (k + 1))
                            for k in range(m + 1)))
    actual_tail = max(abs(rf[0][0] - rfm_diag[0]),
                      abs(rf[1][1] - rfm_diag[1]))
    eta = q ** (m + 1) / (z ** (m + 2) * (1 - q / z))
    require(actual_tail <= eta, "Neumann tail geometric bound")

    rfm = [[rfm_diag[0], Q(0)], [Q(0), rfm_diag[1]]]
    q_m = sub([[Q(1)]], matmul(matmul(transpose(v), rfm), u))
    # Rational upper bounds for the Euclidean norms of U and V.
    u_norm_sq = sum((x[0] ** 2 for x in u), Q(0))
    v_norm_sq = sum((x[0] ** 2 for x in v), Q(0))
    u_norm_bound = Q(1, 8)
    v_norm_bound = Q(1, 4)
    require(u_norm_sq <= u_norm_bound ** 2, "U norm upper enclosure")
    require(v_norm_sq <= v_norm_bound ** 2, "V norm upper enclosure")

    # Every perturbation and inverse estimate remains exact rational.
    q_error = u_norm_bound * v_norm_bound * eta
    q_m_inv = 1 / abs(q_m[0][0])
    require(q_m_inv * q_error < 1, "finite-matrix perturbation condition")
    q_inv_bound = q_m_inv / (1 - q_m_inv * q_error)
    require(abs(1 / qmat[0][0]) <= q_inv_bound, "inverse perturbation bound")

    # Resolvent norm bound from Woodbury, checked by an exact 2x2 PSD test.
    r = 1 / (z - q)
    resolvent_bound = r + r * r * u_norm_bound * v_norm_bound * q_inv_bound
    gram = gram_matrix(direct_resolvent)
    gap = [[resolvent_bound ** 2 - gram[0][0], -gram[0][1]],
           [-gram[1][0], resolvent_bound ** 2 - gram[1][1]]]
    require(gap[0][0] >= 0 and gap[1][1] >= 0 and det2(gap) >= 0,
            "exact operator-norm enclosure via PSD Gram gap")

    # A small perturbation E satisfies the Neumann transfer condition.
    e = [[Q(1, 1000), Q(0)], [Q(0), Q(0)]]
    delta = Q(1, 1000)
    require(delta * resolvent_bound < 1, "resolvent transfer condition")
    perturbed = sub(a, e)
    inv2(perturbed)  # exact non-singularity check

    print("PASS: exact Woodbury identity in a rank-one model")
    print("PASS: Neumann tail is bounded by the geometric remainder")
    print("PASS: finite-matrix perturbation bound encloses Q(z)^(-1)")
    print("PASS: exact rational PSD Gram test encloses the operator norm")
    print("PASS: small residual satisfies the resolvent-transfer condition")
    print("LIMIT: finite-dimensional algebra only; no PDE or interval certificate")


if __name__ == "__main__":
    check()
