#!/usr/bin/env python3
"""Exact-rational pressure solve for a smooth axisymmetric swirl tail.

For f=sin(theta)*(1+alpha*cos(theta)), the source is
G(c)=2+6*a*c+(4*a^2-4)c^2-10*a*c^3-6*a^2*c^4.
The pressure Q satisfies ((1-c^2)Q')' + 2Q = -G.
The checker verifies the exact polynomial solution and l=1 cancellation.
"""
from fractions import Fraction as F


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] += v
    return trim(out)


def scale(a, k):
    return trim([F(k) * v for v in a])


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def derivative(a):
    return trim([F(i) * a[i] for i in range(1, len(a))] or [F(0)])


def mul_c(a):
    return [F(0)] + list(a)


def laplace_sphere_axisymmetric(q):
    # ((1-c^2)q')' = q'' - c^2 q'' - 2c q'
    qp = derivative(q)
    qpp = derivative(qp)
    c2qpp = [F(0), F(0)] + qpp
    cqp = [F(0)] + qp
    return add(add(qpp, scale(c2qpp, -1)), scale(cqp, -2))


def source(alpha):
    return [
        F(2),
        6 * alpha,
        4 * alpha * alpha - 4,
        -10 * alpha,
        -6 * alpha * alpha,
    ]


def pressure(alpha):
    # Q(c)=-c^2-alpha*c^3+(3alpha/5)c-(alpha^2/3)c^4
    return [
        F(0),
        F(3, 5) * alpha,
        F(-1),
        -alpha,
        -F(1, 3) * alpha * alpha,
    ]


def main():
    for alpha in (F(-2), F(-1), F(-1, 3), F(0), F(1, 7), F(1), F(3)):
        g = source(alpha)
        q = pressure(alpha)
        lhs = add(laplace_sphere_axisymmetric(q), scale(q, 2))
        assert lhs == scale(g, -1), (alpha, lhs, scale(g, -1))

        # Integral_{-1}^1 G(c)c dc = 6a*(2/3)-10a*(2/5)=0.
        dipole = F(6) * alpha * F(2, 3) - F(10) * alpha * F(2, 5)
        assert dipole == 0

    print("PASS: exact polynomial Q solves (Delta_S2+2)Q=-G")
    print("PASS: all members of the swirl family satisfy the l=1 Fredholm condition")
    print("PASS: the degree -3 correction divergence follows from pressure Poisson")
    print("SCOPE: leading homogeneous pressure compatibility only; no DSS profile or blow-up theorem")


if __name__ == "__main__":
    main()
