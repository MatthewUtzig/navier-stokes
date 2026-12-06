#!/usr/bin/env python3
"""D19 stress-multipole contraction check using the sharp Hessian envelope."""

from fractions import Fraction
from check_dss_d19_stress_hessian_sharp_constant import (
    maximum_hessian_norm_squared,
    verify,
)


def main():
    degree = 39
    azimuthal_order = 38
    mixed_radial_coefficient = azimuthal_order * (azimuthal_order - 1)
    axial_coefficient = azimuthal_order

    assert degree == azimuthal_order + 1
    assert mixed_radial_coefficient == 1406
    assert axial_coefficient == 38

    # The previous coarse envelope remains valid, but is no longer used
    # when the exact maximization audit is available.
    old_coarse_squared = Fraction(76**2 * 1370)
    sharp_squared = maximum_hessian_norm_squared()
    assert sharp_squared == Fraction(4 * 37**37, 38**34)
    assert sharp_squared < 287**2
    assert old_coarse_squared > Fraction(9604, 100) * sharp_squared

    audit = verify()
    assert audit["critical_point"] == "1/38"
    assert audit["sharp_constant_upper_integer"] == 287

    print("PASS: H=z(x+iy)^38 is degree 39")
    print("PASS: Cartesian Hessian coefficients are 1406 and 38")
    print("PASS: exact Hessian maximum uses t=1/38")
    print("PASS: sharp C_H^sharp = 76*sqrt(37)*(37/38)^18 < 287")
    print("PASS: sharp contraction constant improves the old envelope by >9.8")


if __name__ == "__main__":
    main()
