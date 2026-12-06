#!/usr/bin/env python3
"""Exact Q[r,z] regression for axisymmetric 5D streamfunction identities.

Polynomial representation: {(r_degree, z_degree): Fraction coefficient}.
No floating-point arithmetic and no point-sampling.
"""
from fractions import Fraction as F
import random

R = (1, 0)
Z = (0, 1)


def clean(p):
    return {k: F(v) for k, v in p.items() if v}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return clean(out)


def neg(a):
    return {k: -v for k, v in a.items()}


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, ell), y in b.items():
            key = (i + k, j + ell)
            out[key] = out.get(key, F(0)) + x * y
    return clean(out)


def scale(c, a):
    return clean({k: F(c) * v for k, v in a.items()})


def deriv(a, variable):
    axis = 0 if variable == "r" else 1
    out = {}
    for key, value in a.items():
        degree = key[axis]
        if degree:
            target = list(key)
            target[axis] -= 1
            target = tuple(target)
            out[target] = out.get(target, F(0)) + degree * value
    return clean(out)


def times_r(a):
    return mul({R: F(1)}, a)


def random_phi(rng, terms=14):
    p = {}
    for _ in range(terms):
        i, j = rng.randrange(5), rng.randrange(5)
        p[(i, j)] = p.get((i, j), F(0)) + F(
            rng.randrange(-9, 10), rng.randrange(1, 8)
        )
    return clean(p)


def check_streamfunction(phi):
    pr, pz = deriv(phi, "r"), deriv(phi, "z")
    urr = neg(times_r(pz))       # u^r = -r phi_z
    uz = add(scale(2, phi), times_r(pr))
    a = neg(pz)                  # a = u^r/r = -phi_z

    # Three-dimensional incompressibility.
    div3 = add(add(deriv(urr, "r"), a), deriv(uz, "z"))
    assert not div3, ("div3", div3)

    # Five-dimensional divergence, using 4 transverse dimensions.
    div5 = add(add(scale(4, a), times_r(deriv(a, "r"))), deriv(uz, "z"))
    assert div5 == scale(2, a), ("div5", sub(div5, scale(2, a)))

    # Exact cancellation of the streamfunction transport remainder.
    transport = add(mul(urr, pr), mul(uz, pz))
    cancellation = add(transport, mul(phi, div5))
    assert not cancellation, ("transport", cancellation)

    # Meridional kinetic-energy / lifted Dirichlet-energy boundary identity.
    physical = times_r(add(mul(urr, urr), mul(uz, uz)))
    lifted = mul({(3, 0): F(1)}, add(mul(pr, pr), mul(pz, pz)))
    boundary = scale(2, deriv(mul({(2, 0): F(1)}, mul(phi, phi)), "r"))
    assert not sub(sub(physical, lifted), boundary), "energy boundary identity"


def main():
    rng = random.Random(20261206)
    for _ in range(500):
        check_streamfunction(random_phi(rng))
    print("PASS: 500 exact rational polynomial streamfunction identities")


if __name__ == "__main__":
    main()
