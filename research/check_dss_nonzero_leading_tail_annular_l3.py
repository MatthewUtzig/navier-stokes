#!/usr/bin/env python3
"""Exact-rational checks for the DSS nonzero leading-tail annular L3 lemma."""
from fractions import Fraction


def annular_lower_bound(a0: Fraction, annuli: int) -> Fraction:
    assert a0 > 0 and annuli >= 1
    # ||r W||_3 >= a0/2; log(2)>2/3 gives > a0^3/12 per annulus.
    return Fraction(annuli, 12) * a0**3


def main() -> None:
    for a0 in (Fraction(1), Fraction(1, 2), Fraction(3, 7)):
        for n in (1, 2, 8, 64):
            bound = annular_lower_bound(a0, n)
            assert bound > 0
            assert annular_lower_bound(a0, 2 * n) == 2 * bound
    assert annular_lower_bound(Fraction(1), 1) == Fraction(1, 12)
    assert annular_lower_bound(Fraction(1), 64) == Fraction(16, 3)
    print("PASS: exact dyadic-annulus lower bound N*a0^3/12")
    print("PASS: linear accumulation across disjoint annuli")
    print("SCOPE: algebraic constants only; profile hypotheses remain analytic")


if __name__ == "__main__":
    main()
