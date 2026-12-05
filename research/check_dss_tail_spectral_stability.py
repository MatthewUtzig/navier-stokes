#!/usr/bin/env python3
"""Exact-rational checks for the DSS tail spectral stability constants."""
from fractions import Fraction


def check_modes(max_degree: int = 10_000):
    for degree in range(1, max_degree + 1):
        lam = degree * (degree + 1)
        poloidal_defect = (
            Fraction(lam**3, 1)
            - Fraction(4, 3) * (lam**2 + lam)
        )
        poloidal_factored = Fraction(
            lam * (3 * lam + 2) * (lam - 2), 3
        )
        toroidal_defect = (
            Fraction(lam**2, 1) - Fraction(4, 3) * lam
        )
        toroidal_factored = Fraction(
            lam * (3 * lam - 4), 3
        )
        assert poloidal_defect == poloidal_factored
        assert toroidal_defect == toroidal_factored
        assert poloidal_defect >= 0
        assert toroidal_defect > 0

        if degree == 1:
            assert poloidal_defect == 0
        else:
            poloidal_ratio = poloidal_defect / (lam**2 + lam)
            assert poloidal_ratio >= Fraction(80, 21)

        toroidal_ratio = toroidal_defect / lam
        assert toroidal_ratio >= Fraction(2, 3)

    assert Fraction(160, 42) == Fraction(80, 21)
    assert Fraction(4, 3) == Fraction(2, 1) - Fraction(2, 3)


def main():
    check_modes()
    print("PASS: exact spectral defect factorization for degrees 1..10000")
    print("PASS: poloidal stability gap >= 80/21 above degree one")
    print("PASS: sharp toroidal stability gap = 2/3")
    print("PASS: degree-one poloidal equality mode is isolated")


if __name__ == "__main__":
    main()
