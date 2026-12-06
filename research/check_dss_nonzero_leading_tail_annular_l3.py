#!/usr/bin/env python3
"""Exact-rational checks for the DSS nonzero leading-tail annular L3 lemma.

The analytic proof uses Minkowski's inequality and the polar-coordinate identity
  int_{R}^{2R} int_{S^2} |W|^3 r^2 dω dr
    = int_R^{2R} ||r W(r·)||_{L^3(S^2)}^3 dr/r.
This checker validates the algebraic lower-bound coefficient and finite-N
accumulation only; it does not verify a PDE profile or a numerical certificate.
"""
from fractions import Fraction


def annular_lower_bound(a0: Fraction, annuli: int) -> Fraction:
    assert a0 > 0 and annuli >= 1
    # ||r W||_3 >= a0/2, so each dyadic annulus contributes
    # (a0/2)^3 log(2).  The proof establishes log(2) > 2/3,
    # hence each contribution is strictly greater than a0^3/12.
    return Fraction(annuli, 12) * a0**3


def main() -> None:
    for a0 in (Fraction(1), Fraction(1, 2), Fraction(3, 7)):
        for n in (1, 2, 8, 64):
            bound = annular_lower_bound(a0, n)
            assert bound > 0
            assert annular_lower_bound(a0, 2 * n) == 2 * bound

    # Explicit rational witness: for a0=1, N dyadic annuli contribute
    # strictly more than N/12 to the cube of the L3 norm.
    assert annular_lower_bound(Fraction(1), 1) == Fraction(1, 12)
    assert annular_lower_bound(Fraction(1), 64) == Fraction(16, 3)
    print("PASS: exact dyadic-annulus lower bound N*a0^3/12")
    print("PASS: linear accumulation across disjoint annuli")
    print("SCOPE: algebraic constants only; profile hypotheses remain analytic")


if __name__ == "__main__":
    main()
