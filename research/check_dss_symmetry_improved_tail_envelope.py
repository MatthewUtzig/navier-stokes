"""Exact-rational regression for the symmetry-improved DSS tail envelope.

This tests the coefficient formula only; it does not identify a profile's
symmetry representation or verify any Navier--Stokes certificate.
"""
from fractions import Fraction


def envelope(L: int) -> Fraction:
    if isinstance(L, bool) or not isinstance(L, int) or L < 1:
        raise ValueError("L must be a positive integer")
    return Fraction(10, 7) + Fraction(40, L * (L + 1))


def mode_weight(ell: int) -> Fraction:
    if ell < 1:
        raise ValueError("ell must be positive")
    return Fraction(40, ell * (ell + 1)) + Fraction(10, 7)


def run() -> None:
    assert envelope(1) == Fraction(150, 7)
    assert envelope(2) == Fraction(170, 21)
    assert envelope(3) == Fraction(100, 21)
    assert envelope(4) == Fraction(24, 7)
    for L in range(1, 20):
        assert envelope(L) == mode_weight(L)
        for ell in range(L, L + 50):
            assert mode_weight(ell) <= envelope(L)
            assert mode_weight(ell) > Fraction(10, 7)
    assert envelope(1) > envelope(2) > envelope(3) > envelope(4)
    for bad in (0, -1, 1.5, True):
        try:
            envelope(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid L={bad!r}")


if __name__ == "__main__":
    run()
    print("PASS: exact symmetry-improved spectral envelope")
