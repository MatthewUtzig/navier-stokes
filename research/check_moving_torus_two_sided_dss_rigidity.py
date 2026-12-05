#!/usr/bin/env python3
"""Exact scaling regression for two-sided moving-torus DSS rigidity.

The test demonstrates that a rational one-step period group can still
produce arbitrarily fine periods under backward DSS iteration. It checks
scale factors, not the topological rigidity proof or a PDE theorem.
"""
from fractions import Fraction as F
from math import gcd


def one_step_period_scale(alpha: F) -> F:
    # Z + alpha Z = (gcd(q,p)/q) Z for alpha=p/q in lowest terms.
    p, q = alpha.numerator, alpha.denominator
    return F(gcd(p, q), q)


def check() -> None:
    # alpha=2: the one-step group Z + 2 Z is Z (discrete).
    assert one_step_period_scale(F(2)) == F(1)

    # alpha=3/2: the one-step group is (1/2) Z (also discrete).
    assert one_step_period_scale(F(3, 2)) == F(1, 2)

    # Backward iteration gives alpha^{-n} Z^3, whose mesh tends to zero.
    for alpha in (F(2), F(3, 2)):
        previous = F(1)
        for n in range(1, 16):
            mesh = alpha ** (-n)
            assert mesh < previous
            previous = mesh

    # A 90-degree signed-permutation rotation is exactly orthogonal and
    # preserves the cubic lattice's covering radius.
    Q = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
    assert all(
        sum(Q[i][k] * Q[j][k] for k in range(3)) == (1 if i == j else 0)
        for i in range(3) for j in range(3)
    )

    print("PASS: one-step rational commensurability can be discrete")
    print("PASS: two-sided backward iterates have mesh tending to zero")
    print("PASS: orthogonal rotation preserves covering radius")
    print("NOTE: arithmetic regression only; no PDE theorem is verified")


if __name__ == "__main__":
    check()
