"""Exact-rational coefficient audit for the DSS weak-L(3/2) pressure-tail receipt."""

from fractions import Fraction


def verify_bounds():
    # Classical pi bounds and elementary rational square-root bounds.
    pi_lower = Fraction(3, 1)
    pi_upper = Fraction(22, 7)
    sqrt2_lower = Fraction(7, 5)
    sqrt2_upper = Fraction(10, 7)
    sqrt3_lower = Fraction(5, 3)
    sqrt6_upper = Fraction(5, 2)
    cube_root_upper = Fraction(13, 8)

    assert pi_lower < pi_upper < 6
    assert sqrt2_lower**2 < 2 < sqrt2_upper**2
    assert sqrt3_lower**2 < 3
    assert 6 < sqrt6_upper**2
    assert Fraction(4, 3) * pi_upper < cube_root_upper**3

    # C_L = pi/(8 sqrt(3)) * (4 pi/3)^(1/3).
    c_l_upper = pi_upper / (8 * sqrt3_lower) * cube_root_upper
    assert c_l_upper == Fraction(429, 1120)
    assert c_l_upper < Fraction(2, 5)

    # C_weak = 1/(2 sqrt(2)) * (4 pi/3)^(1/3).
    c_weak_upper = Fraction(1, 1) / (2 * sqrt2_lower) * cube_root_upper
    assert c_weak_upper == Fraction(65, 112)
    assert c_weak_upper < Fraction(3, 5)

    # C_weak,flux = 8 sqrt(2) * (4 pi/3)^(1/3).
    c_weak_flux_upper = 8 * sqrt2_upper * cube_root_upper
    assert c_weak_flux_upper == Fraction(130, 7)
    assert c_weak_flux_upper < 19

    # Pointwise-tail corollary: sqrt(6)/4 < 5/8 and 8 sqrt(6) < 20.
    c_pointwise_pressure_upper = sqrt6_upper / 4
    c_pointwise_flux_upper = 8 * sqrt6_upper
    assert c_pointwise_pressure_upper == Fraction(5, 8)
    assert c_pointwise_flux_upper == 20
    pointwise_flux_ratio_upper = 7 * sqrt6_upper / 44
    assert pointwise_flux_ratio_upper == Fraction(35, 88)
    assert pointwise_flux_ratio_upper < Fraction(2, 5)

    # C_weak * (4 pi/3)^(2/3) = 2 pi/(3 sqrt(2)) < 11/7.
    c_pointwise_weak_upper = 2 * pi_upper / (3 * sqrt2_lower)
    assert c_pointwise_weak_upper == Fraction(220, 147)
    assert c_pointwise_weak_upper < Fraction(11, 7)

    # Rank-one velocity receipt: C_vel,pressure < 39/80 and C_vel,flux < 78/5.
    c_vel_pressure_upper = Fraction(1, 1) / (2 * sqrt3_lower) * cube_root_upper
    assert c_vel_pressure_upper == Fraction(39, 80)
    assert c_vel_pressure_upper < Fraction(1, 2)
    c_vel_flux_upper = 16 / sqrt3_lower * cube_root_upper
    assert c_vel_flux_upper == Fraction(78, 5)
    assert c_vel_flux_upper < 16

    # The new weighted-tail coefficient / (128 R^3) is
    # sqrt(6)/(2 pi sqrt(R)) < 5/12 for R >= 1.
    weighted_ratio_upper = sqrt6_upper / (2 * pi_lower)
    assert weighted_ratio_upper == Fraction(5, 12)
    assert weighted_ratio_upper < Fraction(1, 2)

    # 2^(5/3) < 4, the product/weak-triangle factor for F=E⊗U+W⊗E.
    assert 2**5 < 4**3
    weak_product_sum_factor_upper = Fraction(4, 1)

    return {
        "C_L_upper": c_l_upper,
        "C_weak_pressure_upper": c_weak_upper,
        "C_weak_flux_upper": c_weak_flux_upper,
        "C_vel_pressure_upper": c_vel_pressure_upper,
        "C_vel_flux_upper": c_vel_flux_upper,
        "C_pointwise_pressure_upper": c_pointwise_pressure_upper,
        "C_pointwise_flux_upper": c_pointwise_flux_upper,
        "pointwise_flux_ratio_R_ge_1_upper": pointwise_flux_ratio_upper,
        "C_pointwise_weak_pressure_upper": c_pointwise_weak_upper,
        "weighted_ratio_R_ge_1_upper": weighted_ratio_upper,
        "weak_product_sum_factor_upper": weak_product_sum_factor_upper,
    }


if __name__ == "__main__":
    import json

    print(json.dumps({key: str(value) for key, value in verify_bounds().items()}, indent=2))
