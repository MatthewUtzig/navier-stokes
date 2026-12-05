#!/usr/bin/env python3
"""Exact-rational regression for the angular cross-moment character lemma.

This verifies only the finite-dimensional algebraic sign cancellation, not
existence or symmetry of any Navier--Stokes profile.
"""
from fractions import Fraction as Q


def half_turn(v):
    x, y, z = v
    return (-x, -y, z)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), Q(0))


def check_sample(a, b):
    # A transforms as rho(g)A; B transforms as -rho(g)B.
    transformed_a = half_turn(a)
    transformed_b = tuple(-x for x in half_turn(b))
    assert dot(transformed_a, transformed_b) == -dot(a, b)


def main():
    samples = [
        ((Q(1), Q(2), Q(3)), (Q(4), Q(-2), Q(1))),
        ((Q(1, 3), Q(-7, 5), Q(2, 9)),
         (Q(-5, 4), Q(3, 8), Q(11, 7))),
        ((Q(0), Q(0), Q(1)), (Q(0), Q(0), Q(6, 5))),
    ]
    for a, b in samples:
        check_sample(a, b)
    # For a finite orbit paired by g, h(g.theta)=-h(theta), hence
    # each pair contributes exactly zero to the group average.
    for a, b in samples:
        h = dot(a, b)
        hg = dot(half_turn(a), tuple(-x for x in half_turn(b)))
        assert h + hg == 0
    print(f"PASS: {len(samples)} exact-rational symmetry samples; paired orbit sums vanish")


if __name__ == "__main__":
    main()
