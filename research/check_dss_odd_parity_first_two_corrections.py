#!/usr/bin/env python3
"""Exact-rational checks for odd DSS pressure/velocity coefficients.

Uses only the Python standard library. A rational homogeneous function is
represented as a sparse polynomial divided by (x^2+y^2+z^2)^den.
"""
from fractions import Fraction as Q
from math import comb


def p_clean(a):
    return {e: Q(c) for e, c in a.items() if c}


def p_add(a, b):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, Q(0)) + c
        if out[e] == 0:
            del out[e]
    return out


def p_scale(a, c):
    c = Q(c)
    return {e: c * v for e, v in a.items() if c * v}


def p_mul(a, b):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = tuple(ea[i] + eb[i] for i in range(3))
            out[e] = out.get(e, Q(0)) + ca * cb
    return p_clean(out)


def p_pow(a, n):
    out = {(0, 0, 0): Q(1)}
    for _ in range(n):
        out = p_mul(out, a)
    return out


def p_deriv(a, axis):
    out = {}
    for e, c in a.items():
        if e[axis]:
            ne = list(e)
            n = ne[axis]
            ne[axis] -= 1
            ne = tuple(ne)
            out[ne] = out.get(ne, Q(0)) + c * n
    return p_clean(out)


X = {(1, 0, 0): Q(1)}
Y = {(0, 1, 0): Q(1)}
Z = {(0, 0, 1): Q(1)}
COORDS = [X, Y, Z]
R2 = p_add(p_add(p_mul(X, X), p_mul(Y, Y)), p_mul(Z, Z))
RZERO = ({}, 0)


def rat(num, den=0):
    return (p_clean(num), den)


def r_add(f, g):
    nf, df = f
    ng, dg = g
    d = max(df, dg)
    return rat(
        p_add(p_mul(nf, p_pow(R2, d - df)),
              p_mul(ng, p_pow(R2, d - dg))),
        d,
    )


def r_scale(f, c):
    return rat(p_scale(f[0], c), f[1])


def r_sub(f, g):
    return r_add(f, r_scale(g, -1))


def r_mul(f, g):
    return rat(p_mul(f[0], g[0]), f[1] + g[1])


def r_deriv(f, axis):
    num, den = f
    top = p_mul(R2, p_deriv(num, axis))
    bottom = p_scale(p_mul(COORDS[axis], num), 2 * den)
    return rat(p_add(top, p_scale(bottom, -1)), den + 1)


def r_lap(f):
    return r_add(
        r_add(r_deriv(r_deriv(f, 0), 0),
              r_deriv(r_deriv(f, 1), 1)),
        r_deriv(r_deriv(f, 2), 2),
    )


def r_is_zero(f):
    return not f[0]


def r_equal(f, g):
    return r_is_zero(r_sub(f, g))


def r_grad(f):
    return [r_deriv(f, i) for i in range(3)]


def r_div(v):
    return r_add(
        r_add(r_deriv(v[0], 0), r_deriv(v[1], 1)),
        r_deriv(v[2], 2),
    )


def rv_add(v, w):
    return [r_add(v[i], w[i]) for i in range(3)]


def rv_sub(v, w):
    return [r_sub(v[i], w[i]) for i in range(3)]


def rv_scale(v, c):
    return [r_scale(v[i], c) for i in range(3)]


def rv_lap(v):
    return [r_lap(v[i]) for i in range(3)]


def rv_convect(v, w):
    out = []
    for i in range(3):
        component = RZERO
        for j in range(3):
            component = r_add(component, r_mul(v[j], r_deriv(w[i], j)))
        out.append(component)
    return out


def rv_equal(v, w):
    return all(r_equal(v[i], w[i]) for i in range(3))


def homogeneous_degree(f):
    degrees = {sum(e) for e in f[0]}
    if len(degrees) != 1:
        return None
    return next(iter(degrees)) - 2 * f[1]


def numerator_parity(f):
    parities = {sum(e) % 2 for e in f[0]}
    return next(iter(parities)) if len(parities) == 1 else None


def poly_dot_coords(v):
    out = RZERO
    for i in range(3):
        out = r_add(out, r_mul(rat(COORDS[i]), v[i]))
    return out


def main():
    rho2 = p_add(p_mul(X, X), p_mul(Y, Y))
    rho4 = p_pow(rho2, 2)
    rho6 = p_pow(rho2, 3)
    z2 = p_mul(Z, Z)
    z4 = p_pow(Z, 4)
    z6 = p_pow(Z, 6)

    # U2 = (x(z^2-rho^2)/2, y(z^2-rho^2)/2, z^3) / r^4.
    P0 = [
        p_scale(p_mul(X, p_add(z2, p_scale(rho2, -1))), Q(1, 2)),
        p_scale(p_mul(Y, p_add(z2, p_scale(rho2, -1))), Q(1, 2)),
        p_mul(Z, z2),
    ]
    U0 = [rat(p, 2) for p in P0]

    Q0 = p_add(
        p_scale(p_mul(rho2, z2), Q(-1, 4)),
        p_scale(z4, Q(1, 12)),
    )
    q0 = rat(Q0, 3)

    A1 = p_add(
        p_add(p_scale(rho4, 13), p_scale(p_mul(rho2, z2), -36)),
        p_scale(z4, -29),
    )
    B1 = p_add(
        p_add(p_scale(rho4, 39), p_scale(p_mul(rho2, z2), -20)),
        p_scale(z4, -29),
    )
    W1 = [
        rat(p_scale(p_mul(X, A1), Q(-1, 4)), 4),
        rat(p_scale(p_mul(Y, A1), Q(-1, 4)), 4),
        rat(p_scale(p_mul(Z, B1), Q(-1, 6)), 4),
    ]

    Q1 = p_add(
        p_add(
            p_add(p_scale(rho6, 29),
                  p_scale(p_mul(rho4, z2), -243)),
            p_scale(p_mul(rho2, z4), -261),
        ),
        p_scale(z6, -37),
    )
    q1 = rat(p_scale(Q1, Q(1, 24)), 5)

    A2 = p_add(
        p_add(
            p_add(p_scale(rho6, 352),
                  p_scale(p_mul(rho4, z2), -2445)),
            p_scale(p_mul(rho2, z4), -1902),
        ),
        p_scale(z6, 215),
    )
    B2 = p_add(
        p_add(
            p_add(p_scale(rho6, 704),
                  p_scale(p_mul(rho4, z2), -333)),
            p_scale(p_mul(rho2, z4), -654),
        ),
        p_scale(z6, 43),
    )
    W2 = [
        rat(p_scale(p_mul(X, A2), Q(-1, 24)), 6),
        rat(p_scale(p_mul(Y, A2), Q(-1, 24)), 6),
        rat(p_scale(p_mul(Z, B2), Q(-1, 12)), 6),
    ]

    # First recurrence: W1 = F0 + grad(q0), div(W1) = 0.
    assert r_is_zero(r_div(U0))
    F0 = rv_sub(rv_convect(U0, U0), rv_lap(U0))
    assert r_is_zero(r_add(r_lap(q0), r_div(F0)))
    assert rv_equal(W1, rv_add(F0, r_grad(q0)))
    assert r_is_zero(r_div(W1))

    # Second recurrence: 2 W2 = F1 + grad(q1), div(W2) = 0.
    F1 = rv_sub(
        rv_add(rv_convect(U0, W1), rv_convect(W1, U0)),
        rv_lap(W1),
    )
    assert r_is_zero(r_add(r_lap(q1), r_div(F1)))
    assert rv_equal(rv_scale(W2, 2), rv_add(F1, r_grad(q1)))
    assert r_is_zero(r_div(W2))

    # Claimed homogeneity and inversion parity.
    assert all(homogeneous_degree(v) == -1 for v in U0)
    assert homogeneous_degree(q0) == -2
    assert all(homogeneous_degree(v) == -3 for v in W1)
    assert homogeneous_degree(q1) == -4
    assert all(homogeneous_degree(v) == -5 for v in W2)
    assert all(numerator_parity(v) == 1 for v in U0 + W1 + W2)
    assert numerator_parity(q0) == 0
    assert numerator_parity(q1) == 0

    # V19 = curl(A19), A19 = Re((x+i y)^19) * (x,y,z) / r^20.
    phi19 = {}
    for j in range(10):
        exponent = (19 - 2 * j, 2 * j, 0)
        phi19[exponent] = Q((-1) ** j * comb(19, 2 * j))
    phi19_rat = rat(phi19, 0)
    assert homogeneous_degree(phi19_rat) == 19
    assert numerator_parity(phi19_rat) == 1

    A19 = [rat(p_mul(phi19, COORDS[i]), 10) for i in range(3)]
    V19 = [
        r_sub(r_deriv(A19[2], 1), r_deriv(A19[1], 2)),
        r_sub(r_deriv(A19[0], 2), r_deriv(A19[2], 0)),
        r_sub(r_deriv(A19[1], 0), r_deriv(A19[0], 1)),
    ]
    assert all(homogeneous_degree(v) == -1 for v in V19)
    assert all(numerator_parity(v) == 1 for v in V19)
    assert r_is_zero(r_div(V19))
    assert r_is_zero(poly_dot_coords(V19))
    assert any(v[0] for v in V19)

    print("PASS: U2 is exactly divergence-free, homogeneous of degree -1, and odd.")
    print("PASS: q0 Poisson equation and W1 recurrence hold exactly over Q.")
    print("PASS: W1 is exactly divergence-free, homogeneous of degree -3, and odd.")
    print("PASS: q1 Poisson equation and W2 recurrence hold exactly over Q.")
    print("PASS: W2 is exactly divergence-free, homogeneous of degree -5, and odd.")
    print("PASS: V19 is a nonzero, divergence-free, tangential, odd degree -1 field.")
    print("Scope: exact coefficient identities only; no convergence or blow-up claim.")


if __name__ == "__main__":
    main()
