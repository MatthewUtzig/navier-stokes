#!/usr/bin/env python3
"""Exact-rational degree audit for the next axisymmetric DSS pressure order.

The audit checks the polynomial degree bounds that exclude a forced l=5
pressure source at radial order r^-8. It does not construct a DSS profile.
"""
from __future__ import annotations

from fractions import Fraction as F
import random


def trim(p):
    return {k: v for k, v in p.items() if v}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return trim(out)


def scale(a, factor):
    return trim({k: v * factor for k, v in a.items()})


def mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, F(0)) + x * y
    return trim(out)


def deriv(a):
    return trim({k - 1: k * v for k, v in a.items() if k})


def one_minus_c2_times(a):
    return add(a, scale({k + 2: v for k, v in a.items()}, F(-1)))


def degree(p):
    return max(p, default=-1)


def exact_poly(raw, max_degree, name):
    if not isinstance(raw, dict):
        raise TypeError(f"{name} must be a polynomial dictionary")
    out = {}
    for power, value in raw.items():
        if isinstance(power, bool) or not isinstance(power, int) or power < 0:
            raise TypeError(f"{name} powers must be nonnegative integers")
        if isinstance(value, bool) or not isinstance(value, (int, F)):
            raise TypeError(f"{name} coefficients must be exact integers or Fractions")
        if power > max_degree and value:
            raise ValueError(f"{name} degree exceeds {max_degree}")
        if value:
            out[power] = F(value)
    return trim(out)


def cross_a_d(alpha, sigma, p, q, r):
    """Divergence of (a.grad)D+(D.grad)a, with degrees (-1,-5)."""
    c = {1: F(1)}
    h2 = {0: F(1), 2: F(-1)}
    B = add(
        add(
            scale(mul(c, p), -6 * alpha),
            scale(mul(h2, deriv(p)), alpha / 2),
        ),
        scale(mul(h2, r), -2 * sigma),
    )
    H = add(
        add(
            scale(mul(c, q), -5 * alpha),
            scale(mul(h2, deriv(q)), alpha / 2),
        ),
        scale(mul(c, r), -2 * sigma),
    )
    source = add(
        scale(B, F(-5)),
        scale(deriv(one_minus_c2_times(H)), F(-1)),
    )
    return B, H, source


def self_c(f, g, j):
    """Divergence of (C.grad)C for C of homogeneous degree -3."""
    c = {1: F(1)}
    h2 = {0: F(1), 2: F(-1)}
    B = add(
        add(
            scale(mul(f, f), F(-3)),
            scale(mul(h2, mul(g, deriv(f))), F(-1)),
        ),
        scale(mul(h2, add(mul(g, g), mul(j, j))), F(-1)),
    )
    H = add(
        add(
            scale(mul(f, g), F(-2)),
            mul(c, mul(g, g)),
        ),
        add(
            scale(mul(h2, mul(g, deriv(g))), F(-1)),
            scale(mul(c, mul(j, j)), F(-1)),
        ),
    )
    source = add(
        scale(B, F(-5)),
        scale(deriv(one_minus_c2_times(H)), F(-1)),
    )
    return B, H, source


def check_sample(alpha, sigma, p, q, r, f, g, j):
    if any(isinstance(v, bool) or not isinstance(v, (int, F))
           for v in (alpha, sigma)):
        raise TypeError("alpha and sigma must be exact integers or Fractions")
    p = exact_poly(p, 3, "D radial coefficient P")
    q = exact_poly(q, 2, "D polar coefficient Q")
    r = exact_poly(r, 2, "D azimuthal coefficient R")
    f = exact_poly(f, 2, "C radial coefficient F")
    g = exact_poly(g, 1, "C polar coefficient G")
    j = exact_poly(j, 1, "C azimuthal coefficient J")

    b_ad, h_ad, s_ad = cross_a_d(F(alpha), F(sigma), p, q, r)
    b_cc, h_cc, s_cc = self_c(f, g, j)

    assert degree(b_ad) <= 4, b_ad
    assert degree(h_ad) <= 3, h_ad
    assert degree(s_ad) <= 4, s_ad
    assert degree(b_cc) <= 4, b_cc
    assert degree(h_cc) <= 3, h_cc
    assert degree(s_cc) <= 4, s_cc
    assert s_ad.get(5, F(0)) == 0
    assert s_cc.get(5, F(0)) == 0
    return s_ad, s_cc


def random_poly(rng, max_degree):
    return {
        k: F(rng.randint(-5, 5), rng.randint(1, 7))
        for k in range(max_degree + 1)
    }


def main():
    rng = random.Random(20261205)
    for _ in range(256):
        check_sample(
            F(rng.randint(-3, 3), rng.randint(1, 5)),
            F(rng.randint(-3, 3), rng.randint(1, 5)),
            random_poly(rng, 3),
            random_poly(rng, 2),
            random_poly(rng, 2),
            random_poly(rng, 2),
            random_poly(rng, 1),
            random_poly(rng, 1),
        )

    # For q2 ~ r^-6, Delta(r^-6 Y_l) has coefficient 30-l(l+1).
    assert 30 - 5 * 6 == 0
    assert all(30 - ell * (ell + 1) != 0 for ell in range(5))
    print("PASS: 256 exact-rational polynomial coefficient samples")
    print("a-D cross source degree <= 4; C-C self source degree <= 4")
    print("The r^-8 pressure source has no l=5 component.")
    print("Therefore no r^-6 log(r) P5 pressure term is forced at this order.")
    print("A free harmonic r^-6 P5 term is not excluded.")
    print("Scope: conditional axisymmetric polynomial-tail expansion only.")


if __name__ == "__main__":
    main()
