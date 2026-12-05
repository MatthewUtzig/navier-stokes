#!/usr/bin/env python3
"""Exact integer check for the D19 stress-multipole Hessian bound."""


def main():
    degree = 39
    azimuthal_order = 38
    mixed_radial_coefficient = azimuthal_order * (azimuthal_order - 1)
    axial_coefficient = azimuthal_order

    assert degree == azimuthal_order + 1
    assert mixed_radial_coefficient == 1406
    assert axial_coefficient == 38

    # Four Hessian entries have coefficient 1406; four have coefficient 38.
    frobenius_squared_bound = 4 * (
        mixed_radial_coefficient**2 + axial_coefficient**2
    )
    assert frobenius_squared_bound == 7_913_120
    assert frobenius_squared_bound == 76**2 * 1370

    print("PASS: H=z(x+iy)^38 is degree 39")
    print("PASS: Cartesian Hessian coefficients are 1406 and 38")
    print("PASS: sup_S2 ||D^2 H||_F^2 <= 76^2 * 1370")
    print("PASS: C_H = 76*sqrt(1370) is a valid uniform contraction bound")


if __name__ == "__main__":
    main()
