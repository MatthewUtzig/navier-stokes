#!/usr/bin/env python3
"""Exact-rational checks for the two-lattice dual-annihilator criterion.

The script computes exact residue-class kernels for rational matrices
and checks Pell-sequence witnesses. It does not prove the Pontryagin
double-annihilator theorem or any PDE result.
"""
from fractions import Fraction as F
from itertools import product
from math import lcm


def common_denominator(matrix):
    q = 1
    for row in matrix:
        for value in row:
            q = lcm(q, F(value).denominator)
    return q


def transpose_times_vector(matrix, vector):
    d = len(vector)
    return tuple(
        sum(F(matrix[i][j]) * vector[i] for i in range(d))
        for j in range(d)
    )


def dual_resonance(matrix, vector):
    return all(F(value).denominator == 1
               for value in transpose_times_vector(matrix, vector))


def rational_resonance_classes(matrix):
    """Return q and the exact residue classes of K_M modulo q Z^d."""
    q = common_denominator(matrix)
    d = len(matrix)
    residues = tuple(
        residue for residue in product(range(q), repeat=d)
        if dual_resonance(matrix, residue)
    )
    return q, residues


def pell_pairs(count):
    # (1 + sqrt(2))**n = p_n + q_n sqrt(2).
    p, q = 1, 1
    for _ in range(count):
        yield p, q
        p, q = p + 2*q, p + q


def check_rational_rotation_scale():
    # M = (3/2) R_90, where R_90 is a signed permutation.
    M = (
        (F(0), F(-3, 2), F(0)),
        (F(3, 2), F(0), F(0)),
        (F(0), F(0), F(3, 2)),
    )
    q, residues = rational_resonance_classes(M)
    assert q == 2
    assert residues == ((0, 0, 0),)

    # Since membership depends only on k modulo q, this proves K_M=2Z^3.
    # The finite grid below is an additional implementation regression.
    for k in product(range(-4, 5), repeat=3):
        expected = all(component % 2 == 0 for component in k)
        assert dual_resonance(M, k) == expected, (k, expected)

    # Hence K_M = 2 Z^3 and the closure is (1/2) Z^3.
    for axis in range(3):
        even_basis = tuple(2 if i == axis else 0 for i in range(3))
        odd_basis = tuple(1 if i == axis else 0 for i in range(3))
        assert dual_resonance(M, even_basis)
        assert not dual_resonance(M, odd_basis)


def check_scalar_rational_resonance():
    alpha = F(3, 2)
    q, residues = rational_resonance_classes(((alpha,),))
    assert q == 2 and residues == ((0,),)
    for k in range(-20, 21):
        integral = (alpha * k).denominator == 1
        assert integral == (k % 2 == 0)


def check_pell_small_periods(count=16):
    previous = F(1)
    for p, q in pell_pairs(count):
        norm = p*p - 2*q*q
        assert norm in (-1, 1)
        # |p - q sqrt(2)| = 1/(p + q sqrt(2)) < 1/(p+q).
        bound = F(1, p + q)
        assert bound < previous
        previous = bound


def main():
    check_rational_rotation_scale()
    check_scalar_rational_resonance()
    check_pell_small_periods()
    print("PASS: exact residue-class kernel for rational rotation-scale matrix")
    print("PASS: exact residue-class kernel for rational scalar ratio")
    print("PASS: rational scalar ratio leaves a discrete superlattice")
    print("PASS: Pell witnesses give nonzero periods tending to zero")
    print("NOTE: diag(sqrt(2),1,1) is dense in one direction only")
    print("SCOPE: arithmetic regression only; no PDE theorem is verified")


if __name__ == "__main__":
    main()
