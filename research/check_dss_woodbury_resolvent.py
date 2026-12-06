#!/usr/bin/env python3
"""Exact small-matrix checks for the DSS Woodbury resolvent identities.

This is an algebraic smoke test only. It does not verify an infinite-dimensional
operator, interval enclosure, profile certificate, or Navier-Stokes blow-up.
"""
from fractions import Fraction as Q
from math import sqrt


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
    assert det != 0
    return [[a[1][1] / det, -a[0][1] / det],
            [-a[1][0] / det, a[0][0] / det]]


def spectral_norm2(a):
    x = [[float(v) for v in row] for row in a]
    aa, ab = x[0]
    ba, bb = x[1]
    tr = aa * aa + ab * ab + ba * ba + bb * bb
    det = (aa * bb - ab * ba) ** 2
    largest = (tr + sqrt(max(0.0, tr * tr - 4.0 * det))) / 2.0
    return sqrt(largest)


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
    assert qmat[0][0] != 0
    woodbury = add(
        rf,
        scale(1 / qmat[0][0],
              matmul(matmul(matmul(rf, u), transpose(v)), rf))
    )
    assert direct_resolvent == woodbury

    # Geometric Neumann remainder for R_F,m.
    m = 4
    rfm_diag = []
    for eigenvalue in (f[0][0], f[1][1]):
        rfm_diag.append(sum((eigenvalue ** k) / (z ** (k + 1))
                            for k in range(m + 1)))
    actual_tail = max(abs(rf[0][0] - rfm_diag[0]),
                      abs(rf[1][1] - rfm_diag[1]))
    eta = q ** (m + 1) / (z ** (m + 2) * (1 - q / z))
    assert actual_tail <= eta

    rfm = [[rfm_diag[0], Q(0)], [Q(0), rfm_diag[1]]]
    q_m = sub([[Q(1)]], matmul(matmul(transpose(v), rfm), u))
    u_norm = sqrt(sum(float(x[0] ** 2) for x in u))
    v_norm = sqrt(sum(float(x[0] ** 2) for x in v))
    q_error = u_norm * v_norm * float(eta)
    q_m_inv = 1.0 / abs(float(q_m[0][0]))
    assert q_m_inv * q_error < 1.0
    q_inv_bound = q_m_inv / (1.0 - q_m_inv * q_error)
    assert abs(1.0 / float(qmat[0][0])) <= q_inv_bound + 1e-14

    # Resolvent norm bound from the Woodbury formula.
    r = 1.0 / (float(z) - float(q))
    resolvent_bound = r + r * r * u_norm * v_norm * q_inv_bound
    assert spectral_norm2(direct_resolvent) <= resolvent_bound + 1e-12

    # A small perturbation E satisfies the Neumann transfer condition.
    e = [[Q(1, 1000), Q(0)], [Q(0), Q(0)]]
    delta = Q(1, 1000)
    assert float(delta) * resolvent_bound < 1.0
    perturbed = sub(a, e)
    inv2(perturbed)  # exact non-singularity check

    print("PASS: exact Woodbury identity in a rank-one model")
    print("PASS: Neumann tail is bounded by the geometric remainder")
    print("PASS: finite-matrix perturbation bound encloses Q(z)^(-1)")
    print("PASS: Woodbury resolvent norm bound holds in the toy model")
    print("PASS: small residual satisfies the resolvent-transfer condition")
    print("LIMIT: finite-dimensional algebra only; no PDE or interval certificate")


if __name__ == "__main__":
    check()
