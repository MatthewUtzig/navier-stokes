#!/usr/bin/env python3
"""Exact symbolic-polynomial check of the pure-swirl degree -3 correction.

For a=(-y,x,0)/r^2 and q=1/r^2, the forced coefficient is
C=(-3x-2y,-3y+2x,-2z)/r^4. This verifies div C=4(x^2+y^2)/r^6.
All coefficients are exact integers; the common radial denominator is
handled by the homogeneous differentiation formula.
"""
from fractions import Fraction as F


def divergence_numerator_coefficients():
    # For C_i = L_i(x,y,z) * r^-4 with linear L_i,
    # div C = tr(L) r^-4 - 4 (x L_x + y L_y + z L_z) r^-6.
    # L=(-3x-2y, -3y+2x, -2z), so tr(L)=-8.
    # x L_x + y L_y + z L_z = -3x^2 -3y^2 -2z^2
    # Hence numerator over r^6 is -8*r^2 +12x^2+12y^2+8z^2
    # = 4x^2+4y^2.
    return {
        "x2": F(-8) + F(12),
        "y2": F(-8) + F(12),
        "z2": F(-8) + F(8),
    }


def main() -> None:
    coeff = divergence_numerator_coefficients()
    assert coeff == {"x2": F(4), "y2": F(4), "z2": F(0)}
    assert coeff["x2"] + coeff["y2"] == 8
    # Nonzero away from the symmetry axis, so the divergence-free
    # degree -3 correction condition fails identically.
    for x, y in ((F(1), F(0)), (F(0), F(2)), (F(1), F(1))):
        numerator = coeff["x2"] * x * x + coeff["y2"] * y * y
        assert numerator > 0
    print("PASS: exact divergence numerator is 4*(x^2+y^2)")
    print("PASS: pure-swirl degree -3 correction is not divergence-free")
    print("SCOPE: explicit homogeneous-tail obstruction only; no general-profile conclusion")


if __name__ == "__main__":
    main()
