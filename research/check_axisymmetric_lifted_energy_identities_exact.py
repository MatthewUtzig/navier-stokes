#!/usr/bin/env python3
"""Exact polynomial checks for the axisymmetric 5D lifted energy identities.

The checks establish pointwise algebra only. They do not establish decay,
boundary traces, integration by parts for a solution, or Navier--Stokes
regularity/blow-up.
"""
from fractions import Fraction as F


def clean(p):
    return {k: v for k, v in p.items() if v != 0}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return clean(out)


def scale(c, a):
    return clean({k: c * v for k, v in a.items()})


def mul(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, ell), y in b.items():
            key = (i + k, j + ell)
            out[key] = out.get(key, F(0)) + x * y
    return clean(out)


def dr(a):
    return clean({(i - 1, j): i * v for (i, j), v in a.items() if i})


def dz(a):
    return clean({(i, j - 1): j * v for (i, j), v in a.items() if j})


def rshift(a, n=1):
    return {(i + n, j): v for (i, j), v in a.items()}


def square(a):
    return mul(a, a)


def check_profile(phi):
    phir, phiz = dr(phi), dz(phi)
    ur = scale(F(-1), rshift(phiz))
    uz = add(scale(F(2), phi), rshift(phir))

    # V.grad_5(phi) + phi div_5(V) = 0, with div_5(V)=-2 phi_z.
    transport = add(mul(ur, phir), mul(uz, phiz))
    transport = add(transport, scale(F(-2), mul(phi, phiz)))
    assert not transport, transport

    # r(|u^r|^2+|u^z|^2)-r^3(|phi_r|^2+|phi_z|^2)
    # = 2 d_r(r^2 phi^2).
    lhs = rshift(add(square(ur), square(uz)))
    lhs = add(lhs, scale(F(-1), rshift(add(square(phir), square(phiz)), 3)))
    rhs = scale(F(2), dr(rshift(square(phi), 2)))
    assert add(lhs, scale(F(-1), rhs)) == {}, (lhs, rhs)


def check_swirl(xi):
    xir, xiz = dr(xi), dz(xi)
    utheta = rshift(xi)
    dutheta_r = add(xi, rshift(xir))
    dutheta_z = rshift(xiz)

    # r[(d_r u^theta)^2+(d_z u^theta)^2+(u^theta/r)^2]
    # -r^3[(d_r xi)^2+(d_z xi)^2] = d_r(r^2 xi^2).
    lhs = rshift(add(add(square(dutheta_r), square(dutheta_z)), square(xi)))
    rhs_bulk = rshift(add(square(xir), square(xiz)), 3)
    rhs_flux = dr(rshift(square(xi), 2))
    residual = add(add(lhs, scale(F(-1), rhs_bulk)), scale(F(-1), rhs_flux))
    assert not residual, residual
    assert utheta == rshift(xi)


def main():
    profiles = [
        {(0, 0): F(1, 3), (1, 0): F(2), (0, 1): F(-1, 2),
         (2, 1): F(3, 5), (1, 2): F(-7, 4), (3, 0): F(2, 7)},
        {(0, 2): F(5, 6), (1, 1): F(-2, 3), (2, 0): F(7, 5),
         (0, 0): F(-4, 9), (2, 2): F(1, 11)},
        {(1, 0): F(1), (0, 1): F(1), (3, 1): F(-3, 8),
         (1, 3): F(5, 12), (4, 0): F(2, 13)},
    ]
    for phi in profiles:
        check_profile(phi)

    swirls = [
        {(0, 0): F(1, 2), (1, 1): F(2, 3), (2, 0): F(-1, 5),
         (0, 2): F(3, 7)},
        {(1, 0): F(2), (0, 1): F(-3, 4), (3, 2): F(1, 9),
         (2, 1): F(-5, 6)},
    ]
    for xi in swirls:
        check_swirl(xi)

    print("PASS: exact 5D transport cancellation for 3 rational polynomial profiles")
    print("PASS: exact meridional kinetic-energy boundary-flux identity")
    print("PASS: exact swirl dissipation boundary-flux identity for 2 profiles")


if __name__ == "__main__":
    main()
