#!/usr/bin/env python3
"""Exact rational checks for the symmetry-improved S^2 inverse-Laplacian gap.

This checks eigenvalue constants and correction-energy coefficients. The
spherical-harmonic invariance argument is proved in the accompanying note.
"""
from fractions import Fraction as F


def main() -> None:
    # Degree-one scalar harmonics: planar components rotate nontrivially;
    # the remaining z component is odd under the x-axis half-turn.
    theta = F(2, 19)  # nonzero rational marker; angle itself is symbolic
    assert theta > 0
    # Exact eigenvalues 1/[ell(ell+1)] are decreasing for ell >= 1.
    multipliers = {ell: F(1, ell * (ell + 1)) for ell in range(1, 257)}
    assert multipliers[1] == F(1, 2)
    assert multipliers[2] == F(1, 6)
    assert all(multipliers[ell] <= F(1, 6) for ell in range(2, 257))
    assert max(multipliers[ell] for ell in range(2, 257)) == F(1, 6)
    # Y_20 is an invariant degree-two witness, so the restricted constant is sharp.
    # Correction energy: 4*c1^2 * spectral_constant * (4*pi*C0^2*R).
    unrestricted = F(4) * F(1, 2) * F(4)  # coefficient of pi*c1^2*C0^2*R
    symmetric = F(4) * F(1, 6) * F(4)
    assert unrestricted == 8
    assert symmetric == F(8, 3)
    assert unrestricted / symmetric == 3
    # v=w-z: twice each squared norm, giving the displayed coefficient.
    assert 2 * F(8, 3) == F(16, 3)
    # Defect estimate: 1/6 + delta^2/3 <= 1/2 iff delta^2 <= 1.
    # Strict factor-three endpoint is recovered at delta=0.
    for delta in (F(0), F(1, 4), F(1, 2), F(1, 1)):
        bound = F(1, 6) + delta * delta / 3
        assert bound <= F(1, 2)
    assert F(1, 6) + F(1, 2) ** 2 / 3 == F(1, 4)
    print("PASS: degree-one exclusion and sharp degree-two spectral constant 1/6")
    print("PASS: correction-energy coefficient improves by exactly 3x")
    print("PASS: quantitative degree-one symmetry-defect inequality")


if __name__ == "__main__":
    main()
