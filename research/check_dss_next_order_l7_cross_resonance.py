#!/usr/bin/env python3
"""Exact-rational audit of the C-D cross source at the next DSS pressure order."""
from __future__ import annotations
from fractions import Fraction as F
import random


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v}


def scale(a, s):
    return {k: v*s for k, v in a.items() if v*s}


def mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i+j] = out.get(i+j, F(0)) + x*y
    return {k: v for k, v in out.items() if v}


def deriv(a):
    return {k-1: k*v for k, v in a.items() if k and k*v}


def h2mul(a):
    return add(a, scale({k+2: v for k, v in a.items()}, F(-1)))


def degree(a):
    return max(a, default=-1)


def cross_cd(f, g, j, p, q, r):
    """Return B,H,S for div((C.grad)D+(D.grad)C), C~r^-3,D~r^-5."""
    B = add(
        add(scale(mul(f, p), -8),
            scale(h2mul(add(mul(g, deriv(p)), mul(q, deriv(f)))), -1)),
        scale(h2mul(add(mul(g, q), mul(j, r))), -2),
    )
    H = add(
        add(scale(mul(f, q), -4), scale(mul(p, g), -2)),
        add(scale(mul({1: F(1)}, mul(g, q)), 2),
            add(scale(h2mul(deriv(mul(g, q))), -1),
                scale(mul({1: F(1)}, mul(j, r)), -2))),
    )
    S = add(scale(B, -7), scale(deriv(h2mul(H)), -1))
    return B, H, S


def exact_poly(raw, max_degree, name):
    if not isinstance(raw, dict):
        raise TypeError(name)
    out = {}
    for k, v in raw.items():
        if isinstance(k, bool) or not isinstance(k, int) or k < 0:
            raise TypeError(name + " powers")
        if isinstance(v, bool) or not isinstance(v, (int, F)):
            raise TypeError(name + " coefficients")
        if k > max_degree and v:
            raise ValueError(name + " degree")
        if v:
            out[k] = F(v)
    return out


def check(f, g, j, p, q, r):
    f=exact_poly(f,2,"F"); g=exact_poly(g,1,"G"); j=exact_poly(j,1,"J")
    p=exact_poly(p,5,"P"); q=exact_poly(q,4,"Q"); r=exact_poly(r,4,"R")
    b,h,s=cross_cd(f,g,j,p,q,r)
    assert degree(b) <= 7, b
    assert degree(h) <= 6, h
    assert degree(s) <= 7, s
    c7 = (56*f.get(2,F(0))*p.get(5,F(0))
          -46*f.get(2,F(0))*q.get(4,F(0))
          -51*g.get(1,F(0))*p.get(5,F(0))
          +42*g.get(1,F(0))*q.get(4,F(0))
          -30*j.get(1,F(0))*r.get(4,F(0)))
    assert s.get(7,F(0)) == c7, (s.get(7,F(0)),c7)
    assert all(k <= 7 for k in s)
    return s


def randpoly(rng,n):
    return {k:F(rng.randint(-4,4),rng.randint(1,7)) for k in range(n+1)}


def main():
    rng=random.Random(20261205)
    for _ in range(512):
        check(randpoly(rng,2),randpoly(rng,1),randpoly(rng,1),
              randpoly(rng,5),randpoly(rng,4),randpoly(rng,4))
    # Every top-degree monomial channel is independently exposed.
    cases=[({2:F(1)},{},{},{5:F(1)},{},{}),
           ({2:F(1)},{},{},{},{4:F(1)},{}),
           ({},{1:F(1)},{},{5:F(1)},{},{}),
           ({},{1:F(1)},{},{},{4:F(1)},{}),
           ({},{},{1:F(1)},{},{},{4:F(1)})]
    expected=[56,-46,-51,42,-30]
    for args, coefficient in zip(cases,expected):
        s=check(*args)
        assert s.get(7,F(0)) == coefficient
    print("PASS: 512 exact-rational coefficient samples")
    print("PASS: all five top-degree monomial channels")
    print("PASS: source degree <= 7 and exact c^7 coefficient")
    print("Scope: conditional C-D axisymmetric polynomial-tail calculation")

if __name__ == '__main__':
    main()
