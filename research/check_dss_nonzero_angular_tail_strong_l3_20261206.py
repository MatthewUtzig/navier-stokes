#!/usr/bin/env python3
"""Exact-rational regression for the angular-tail Minkowski lower bound.

This finite-dimensional test checks algebra only. It does not verify a
continuum profile, angular quadrature, or any DSS certificate.
"""
from fractions import Fraction as F


def weighted_l3_cubed(values, weights):
    assert len(values) == len(weights)
    assert all(w > 0 for w in weights)
    return sum(w * abs(v) ** 3 for v, w in zip(values, weights))


def test_reverse_triangle_l3():
    # Equal angular-cell weights make ||a||_3=1 and ||e||_3=1/2 exactly.
    a = (F(1), F(1))
    e = (F(1, 2), F(-1, 2))
    weights = (F(1, 2), F(1, 2))
    a3 = weighted_l3_cubed(a, weights)
    e3 = weighted_l3_cubed(e, weights)
    sum3 = weighted_l3_cubed(tuple(x + y for x, y in zip(a, e)), weights)
    assert a3 == 1
    assert e3 == F(1, 8)
    # Minkowski lower bound: ||a+e||_3 >= ||a||_3-||e||_3 = 1/2.
    assert sum3 >= F(1, 8)


if __name__ == "__main__":
    test_reverse_triangle_l3()
    print("PASS: exact-rational finite-dimensional L3 reverse-triangle regression")
    print("SCOPE: regression only; continuum proof is in the accompanying note")
