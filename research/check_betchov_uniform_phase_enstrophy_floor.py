#!/usr/bin/env python3
"""Exact-rational regression for the uniform phasewise enstrophy floor.

This checks constants, scalar optimizers and scaling only. The PDE identity,
Betchov relation, Sobolev inequality and cutoff limits are analytic inputs.
"""
from fractions import Fraction as F


def check_young_and_threshold() -> None:
    # a^4 * pi^4 = 16 / 3^9 for a = 2/(3^(9/4) pi).
    a4_pi4 = F(16, 3**9)
    # 27 a^4 / (128 nu^3) = 1 / (5832 pi^4 nu^3).
    cubic_coefficient_pi4 = F(27, 128) * a4_pi4
    assert cubic_coefficient_pi4 == F(1, 5832)

    # The threshold Z_c satisfies c Z_c^2 = 1/2.
    zc_sq_over_pi4_nu3 = F(1, 2) / cubic_coefficient_pi4
    assert zc_sq_over_pi4_nu3 == 2916
    # X_c^4 / (pi^4 nu^3) = Z_c^2 / (pi^4 nu^3).
    assert zc_sq_over_pi4_nu3 == F(54**2)


def check_minimum_phase_optimizers() -> None:
    for nu in (F(1, 4), F(2, 3), F(1), F(3, 2), F(7, 4)):
        # z=q^2.  X-floor minimizer: z=3/(4 nu).
        z_x = F(3, 4) / nu
        assert 4 * nu * z_x == 3
        assert 4 * nu * (z_x / 2) - 3 < 0
        assert 4 * nu * (2 * z_x) - 3 > 0
        x_min_fourth = F(4, 3)**4 * nu**4 * z_x
        assert x_min_fourth == F(64, 27) * nu**3

        # Y-floor minimizer: z=1/(12 nu).
        z_y = F(1, 12) / nu
        assert 12 * nu * z_y == 1
        y_min_fourth = 4**4 * nu**4 * z_y**3
        assert y_min_fourth == F(4, 27) * nu

        # Joint product minimizer: z=1/(4 nu).
        z_product = F(1, 4) / nu
        assert nu**2 * z_product + nu / 2 + F(1, 16) / z_product == nu


def check_peak_and_tracking_constants() -> None:
    # a^(-4)/pi^4 = 3^9/16.
    a_inverse_fourth = F(3**9, 16)
    x_floor_fourth = a_inverse_fourth * F(64, 27)
    y_floor_fourth = a_inverse_fourth * F(4, 27)
    assert x_floor_fourth == 2916
    assert y_floor_fourth == F(729, 4)

    # (81 sqrt(3)/4)^2 = 3^9/16, the joint product floor.
    assert F((81**2) * 3, 4**2) == a_inverse_fourth

    # The all-time tracking lower constant is X_c/2.
    assert F(2916, 2**4) == F(729, 4)
    # Similarity scaling: ||grad_x u||_2 = tau^(-1/4)||grad_y U||_2.
    assert F(-1, 1) + F(3, 2) / 2 == F(-1, 4)


def main() -> None:
    check_young_and_threshold()
    check_minimum_phase_optimizers()
    check_peak_and_tracking_constants()
    print("PASS: exact Young coefficient and uniform enstrophy threshold")
    print("PASS: minimum-phase X, Y and joint-product optimizers")
    print("PASS: tracking constant and three-dimensional similarity scaling")
    print("SCOPE: rational regression only; analytic PDE hypotheses remain explicit")


if __name__ == "__main__":
    main()
