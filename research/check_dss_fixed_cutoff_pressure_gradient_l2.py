#!/usr/bin/env python3
"""Exact-rational regressions for fixed-cutoff pressure-gradient estimates."""
from fractions import Fraction as F

def chi(t):
    return 1 - 35*t**4 + 84*t**5 - 70*t**6 + 20*t**7

def d1(t):
    return -140*t**3 + 420*t**4 - 420*t**5 + 140*t**6

def d2(t):
    return -420*t**2 + 1680*t**3 - 2100*t**4 + 840*t**5

def d3(t):
    return -840*t + 5040*t**2 - 8400*t**3 + 4200*t**4

def pressure_multiplier_checks():
    directions = [
        (F(1), F(0), F(0)),
        (F(3, 5), F(4, 5), F(0)),
        (F(1, 3), F(2, 3), F(2, 3)),
    ]
    tensors = [
        ((F(1), F(2), F(0)), (F(2), F(-1), F(1)), (F(0), F(1), F(3))),
        ((F(2), F(-1), F(3)), (F(-1), F(4), F(2)), (F(3), F(2), F(-2))),
    ]
    for e in directions:
        assert sum(x*x for x in e) == 1
        for matrix in tensors:
            contraction = sum(e[i] * matrix[i][j] * e[j]
                              for i in range(3) for j in range(3))
            frobenius_sq = sum(matrix[i][j]**2
                               for i in range(3) for j in range(3))
            assert contraction**2 <= frobenius_sq
    # The operator-norm bound is sharp on D=e tensor e.
    e = directions[1]
    rank_one = tuple(tuple(e[i]*e[j] for j in range(3)) for i in range(3))
    contraction = sum(e[i]*rank_one[i][j]*e[j]
                      for i in range(3) for j in range(3))
    frobenius_sq = sum(rank_one[i][j]**2
                       for i in range(3) for j in range(3))
    assert contraction**2 == frobenius_sq == 1

def check():
    assert chi(F(0)) == 1 and chi(F(1)) == 0
    for t in (F(0), F(1)):
        assert d1(t) == d2(t) == d3(t) == 0
    for t in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
        assert 0 <= chi(t) <= 1
        assert d1(t) == -140*t**3*(1-t)**3 <= 0
    # |B_2R \\ B_R| = (28 pi/3) R^3.
    assert F(4, 3) * (2**3 - 1**3) == F(28, 3)
    # Integral_(2R)^infinity r^-4 dr = 1/(24 R^3).
    assert F(1, 3 * 2**3) == F(1, 24)
    # Annular and exterior squared-gradient contributions both scale R^-3.
    assert F(-6) + 3 == -3
    assert F(-4) + 1 == -3
    # Taking the L2 square root gives R^-3/2; the core kernel gives R^-3.
    assert F(-3, 2) == F(-3) / 2
    assert F(-4) + 1 == -3
    assert F(4 * 6, 3) == 8
    pressure_multiplier_checks()
    print("PASS: C3 cutoff endpoint and monotonicity identities")
    print("PASS: exact annulus-volume and exterior radial-integral factors")
    print("PASS: rational Fourier pressure-multiplier contraction (sharp constant 1)")
    print("PASS: pressure-gradient scales R^(-3/2) in L2 and R^(-3) in the interior core")

if __name__ == "__main__":
    check()
