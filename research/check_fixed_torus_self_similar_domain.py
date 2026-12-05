#!/usr/bin/env python3
"""Exact rational checks of the torus period under backward similarity."""
from fractions import Fraction as F
from math import isqrt

def sqrt_fraction(q: F) -> F:
    if q <= 0:
        raise ValueError("positive ratio required")
    a, b = isqrt(q.numerator), isqrt(q.denominator)
    if a*a != q.numerator or b*b != q.denominator:
        raise ValueError("ratio is not a rational square")
    return F(a, b)

def main() -> None:
    L = F(3, 2)
    T = F(5, 4)
    samples = [(F(1), F(1, 4)), (F(1), F(1, 9)),
               (F(4), F(1)), (F(9, 4), F(1, 4))]
    for tau1, tau2 in samples:
        ell1_sq = L * L / tau1
        ell2_sq = L * L / tau2
        ratio = sqrt_fraction(ell2_sq / ell1_sq)
        assert ratio == sqrt_fraction(tau1 / tau2)
        assert ratio != 1
    assert L * L / T == F(9, 5)
    print("PASS: rescaled physical torus period is L/sqrt(tau)")
    print("PASS: exact rational samples show the lattice changes with similarity time")
    print("SCOPE: domain-scaling identity only; no general torus blow-up exclusion")

if __name__ == "__main__":
    main()
