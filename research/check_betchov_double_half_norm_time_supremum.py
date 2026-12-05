#!/usr/bin/env python3
"""Exact-rational regression for the double-half-norm Betchov refinement."""
from fractions import Fraction as F


def check_fourier_half_norms() -> None:
    # One divergence-free Fourier mode: k dot a = 0.
    k = (1, 2, 2)
    a = (2, -1, 0)
    k2 = sum(v * v for v in k)
    a2 = sum(v * v for v in a)
    dot = sum(k[i] * a[i] for i in range(3))
    assert k2 == 9 and a2 == 5 and dot == 0

    grad_w_sq = k2 * a2
    strain_sq = F(1, 2) * k2 * a2 + F(1, 2) * dot**2
    hessian_sq = k2**2 * a2
    grad_strain_sq = (
        F(1, 2) * k2**2 * a2 + F(1, 2) * k2 * dot**2
    )
    assert strain_sq == F(grad_w_sq, 2)
    assert grad_strain_sq == F(hessian_sq, 2)


def check_sobolev_coefficients() -> None:
    # Coefficients with pi removed:
    # C_new = 2 / (3^(9/4) pi),
    # C_old = 4 / (9 * 6^(1/4) pi).
    # Their fourth-power ratio is exactly 1/8 = (2^(-3/4))^4.
    new_fourth = F(16, 3**9)
    old_fourth = F(128, 3**9)
    assert new_fourth / old_fourth == F(1, 8)

    # C_new^(-2) / pi^2 = 81 sqrt(3) / 4.
    # Squaring removes the radical.
    product_floor_sq = F((81**2) * 3, 4**2)
    assert product_floor_sq == F(3**9, 16)


def check_scalar_minimizers() -> None:
    for nu in (F(1, 2), F(1), F(3, 2), F(2), F(7, 3)):
        r_x = F(3, 4) / nu
        r_y = F(1, 12) / nu
        r_product = F(1, 4) / nu

        # Derivative numerators have one positive zero each.
        assert 4 * nu * r_x == 3
        assert 12 * nu * r_y == 1
        assert nu**2 - F(1, 16) / r_product**2 == 0
        assert 4 * nu * (r_x / 2) - 3 < 0
        assert 4 * nu * (2 * r_x) - 3 > 0
        assert 12 * nu * (r_y / 2) - 1 < 0
        assert 12 * nu * (2 * r_y) - 1 > 0

        # At r_x the second X-term is one third of the first, so
        # f_X(r_x) = (4/3) nu r_x^(1/4).
        x_min_fourth = F(4, 3)**4 * nu**4 * r_x
        assert x_min_fourth == F(64, 27) * nu**3

        # At r_y the second Y-term is three times the first, so
        # f_Y(r_y) = 4 nu r_y^(3/4).
        y_min_fourth = 4**4 * nu**4 * r_y**3
        assert y_min_fourth == F(4, 27) * nu

        # The joint product expression has minimum nu at r=1/(4 nu).
        g = nu**2 * r_product + nu / 2 + F(1, 16) / r_product
        assert g == nu


def check_peak_floor_constants() -> None:
    # C_new^(-4) = 3^9 pi^4 / 16. Multiplying by the
    # fourth powers of the scalar minima gives (3 sqrt(6))^4
    # and (3 sqrt(6)/2)^4, respectively.
    c_inverse_fourth_without_pi = F(3**9, 16)
    x_min_fourth_without_pi = c_inverse_fourth_without_pi * F(64, 27)
    y_min_fourth_without_pi = c_inverse_fourth_without_pi * F(4, 27)
    assert x_min_fourth_without_pi == 2916
    assert y_min_fourth_without_pi == F(729, 4)


def main() -> None:
    check_fourier_half_norms()
    check_sobolev_coefficients()
    check_scalar_minimizers()
    check_peak_floor_constants()
    print("PASS: both divergence-free symmetric-gradient half-norm identities")
    print("PASS: exact Sobolev coefficient improvement 2^(-3/4)")
    print("PASS: exact scalar minimizers and ratio-free product floor")
    print("PASS: individual peak-floor constants")
    print("SCOPE: rational regression only; analytic hypotheses remain explicit")


if __name__ == "__main__":
    main()
