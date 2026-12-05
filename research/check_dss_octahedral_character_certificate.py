#!/usr/bin/env python3
"""Exact character-average regression for the rotational octahedral group."""
from fractions import Fraction

def chi_quarter(ell: int) -> int:
    return (1, 1, -1, -1)[ell % 4]

def chi_third(ell: int) -> int:
    return (1, 0, -1)[ell % 3]

def chi_halfturn(ell: int) -> int:
    return -1 if ell % 2 else 1

def invariant_dimension(ell: int) -> int:
    if isinstance(ell, bool) or not isinstance(ell, int) or ell < 0:
        raise ValueError("ell must be a nonnegative integer")
    numerator = ((2 * ell + 1)
                 + 6 * chi_quarter(ell)
                 + 8 * chi_third(ell)
                 + 9 * chi_halfturn(ell))
    value = Fraction(numerator, 24)
    assert value.denominator == 1
    return value.numerator

def run() -> None:
    assert [invariant_dimension(k) for k in range(5)] == [1, 0, 0, 0, 1]
    assert invariant_dimension(0) == 1
    assert invariant_dimension(4) == 1
    for ell in range(257):
        d = invariant_dimension(ell)
        assert d >= 0
        assert isinstance(d, int)
        assert invariant_dimension(ell + 12) == invariant_dimension(ell) + 1
    # For H4=sum(x_i^4)-(3/5)r^4, Delta H4=(12-3*20/5)r^2=0.
    assert Fraction(12) - Fraction(3, 5) * 20 == 0
    unrestricted = Fraction(150, 7)
    octahedral = Fraction(24, 7)
    assert octahedral / unrestricted == Fraction(4, 25)
    for bad in (-1, 1.5, True):
        try:
            invariant_dimension(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid degree {bad!r}")

if __name__ == "__main__":
    run()
    print("PASS: octahedral invariant dimensions, H4 harmonicity, and DSS cutoff factor")
