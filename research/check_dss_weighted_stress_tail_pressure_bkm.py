"""Exact-rational checker for the time-integrated weighted stress-tail route."""
from fractions import Fraction
from math import isqrt


def _q(value, name, *, positive=False, nonnegative=False):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise ValueError(f"{name} must be an exact integer or Fraction")
    result = Fraction(value)
    if positive and result <= 0:
        raise ValueError(f"{name} must be positive")
    if nonnegative and result < 0:
        raise ValueError(f"{name} must be nonnegative")
    return result


def sqrt_upper(value, scale=10**9):
    """Smallest multiple of 1/scale known to be >= sqrt(value)."""
    q = _q(value, "square-root input", nonnegative=True)
    if isinstance(scale, bool) or not isinstance(scale, int) or scale < 1:
        raise ValueError("scale must be a positive integer")
    scaled_num = q.numerator * scale * scale
    floor_root = isqrt(scaled_num // q.denominator)
    if floor_root * floor_root * q.denominator < scaled_num:
        floor_root += 1
    return Fraction(floor_root, scale)


def pointwise_rminus2_weighted_tail_upper(*, period, radius, stress_coefficient):
    """Rational consequence of |F(s,y)| <= C_F |y|^-2 and pi < 22/7."""
    p = _q(period, "period", positive=True)
    cf = _q(stress_coefficient, "stress coefficient", nonnegative=True)
    if isinstance(radius, bool) or not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")
    return Fraction(11, 28) * p * cf / (radius * radius)


def pressure_operator_l3_upper_from_directional_riesz_norm():
    """Nine tensor components times the squared L3 norm sqrt(3)^2."""
    return Fraction(27)


def h1_weighted_tail_upper(
    *, radius, error_gradient_time_l2_squared_upper,
    velocity_gradient_time_l2_squared_upper,
    profile_gradient_time_l2_squared_upper, sqrt_scale=10**9,
):
    """Hardy + time Cauchy upper bound for the integrated weighted stress tail."""
    if isinstance(radius, bool) or not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")
    e2 = _q(error_gradient_time_l2_squared_upper, "error gradient receipt", nonnegative=True)
    u2 = _q(velocity_gradient_time_l2_squared_upper, "velocity gradient receipt", nonnegative=True)
    w2 = _q(profile_gradient_time_l2_squared_upper, "profile gradient receipt", nonnegative=True)
    return (
        sqrt_upper(e2, sqrt_scale)
        * (sqrt_upper(u2, sqrt_scale) + sqrt_upper(w2, sqrt_scale))
        / radius
    )


def weighted_tail_pressure_caccioppoli_bkm_bounds(
    *, profile_enstrophy_mass_lower, gradient_operator_l2_squared_upper,
    period, radius, local_l6_error_sup_upper, local_combined_l6_upper,
    pressure_operator_l3_upper, weighted_stress_tail_integral_upper,
    profile_gradient_linf_upper, profile_velocity_linf_upper,
    cutoff_gradient_linf_upper, cutoff_drift_linf_upper,
    residual_l2_time_integral_upper=0, periods=1, sqrt_scale=10**9,
):
    """Return exact-rational far-pressure, Caccioppoli, and BKM receipts.

    weighted_stress_tail_integral_upper is T_{n,R} =
      integral_{I_n} integral_{|y|>4R} |y|^-3 |U tensor U-W tensor W|_F dy ds.
    It is time-integrated already; do not multiply it by the period again.
    """
    mass = _q(profile_enstrophy_mass_lower, "profile enstrophy mass", positive=True)
    c_g = _q(gradient_operator_l2_squared_upper, "global C_G", positive=True)
    p = _q(period, "period", positive=True)
    e = _q(local_l6_error_sup_upper, "local L6 error", nonnegative=True)
    m6 = _q(local_combined_l6_upper, "local combined L6", nonnegative=True)
    cp3 = _q(pressure_operator_l3_upper, "L3 pressure operator", positive=True)
    tail = _q(weighted_stress_tail_integral_upper, "weighted stress tail", nonnegative=True)
    gamma = _q(profile_gradient_linf_upper, "profile gradient", nonnegative=True)
    mw = _q(profile_velocity_linf_upper, "profile local velocity", nonnegative=True)
    cphi = _q(cutoff_gradient_linf_upper, "cutoff gradient", nonnegative=True)
    dphi = _q(cutoff_drift_linf_upper, "cutoff drift", nonnegative=True)
    rho = _q(residual_l2_time_integral_upper, "profile residual", nonnegative=True)

    if isinstance(radius, bool) or not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")
    if isinstance(periods, bool) or not isinstance(periods, int) or periods < 1:
        raise ValueError("periods must be a positive integer")
    if mass > 3 * c_g * p:
        raise ValueError("profile enstrophy mass exceeds global Hodge-period upper bound")

    initial_l2_squared = 16 * radius**2 * e**2
    near_pressure_flux = 6 * p * radius**2 * cp3 * m6 * e**2
    far_pressure_flux = 128 * radius**3 * e * tail
    residual_pairing = 4 * radius * e * rho
    caccioppoli_coeff = (
        Fraction(1, 4) + gamma + 2 * cphi**2 + cphi * mw + dphi / 2
    )
    caccioppoli_budget = (
        16 * p * radius**2 * caccioppoli_coeff * e**2
        + 6 * p * cphi * radius**2 * e**3
        + 2 * cphi * (near_pressure_flux + far_pressure_flux)
        + residual_pairing
    )
    gradient_squared_upper = initial_l2_squared + 2 * caccioppoli_budget
    gradient_upper = sqrt_upper(gradient_squared_upper, sqrt_scale)

    profile_root_upper = sqrt_upper(3 * c_g, sqrt_scale)
    period_root_upper = sqrt_upper(2 * p, sqrt_scale)
    profile_phase_mass_lower = mass / profile_root_upper
    period_curl_error_upper = period_root_upper * gradient_upper
    bkm_margin_lower = profile_phase_mass_lower - period_curl_error_upper
    if bkm_margin_lower <= 0:
        raise ValueError("weighted-tail Caccioppoli budget does not clear BKM margin")

    volume_root_upper = sqrt_upper(Fraction(88 * radius**3, 21), sqrt_scale)
    per_period_bkm_lower = bkm_margin_lower / volume_root_upper
    return {
        "initial_local_l2_squared_upper": initial_l2_squared,
        "near_pressure_flux_upper": near_pressure_flux,
        "far_pressure_flux_upper": far_pressure_flux,
        "profile_residual_pairing_upper": residual_pairing,
        "caccioppoli_budget_upper": caccioppoli_budget,
        "gradient_squared_upper": gradient_squared_upper,
        "gradient_spacetime_error_upper": gradient_upper,
        "profile_phase_mass_lower": profile_phase_mass_lower,
        "period_curl_error_upper": period_curl_error_upper,
        "bkm_margin_lower": bkm_margin_lower,
        "per_period_bkm_lower": per_period_bkm_lower,
        "periods": periods,
        "total_bkm_lower": periods * per_period_bkm_lower,
    }


def main():
    result = weighted_tail_pressure_caccioppoli_bkm_bounds(
        profile_enstrophy_mass_lower=Fraction(1, 10),
        gradient_operator_l2_squared_upper=Fraction(1),
        period=Fraction(1, 2),
        radius=1,
        local_l6_error_sup_upper=Fraction(1, 100000),
        local_combined_l6_upper=Fraction(3),
        pressure_operator_l3_upper=pressure_operator_l3_upper_from_directional_riesz_norm(),
        weighted_stress_tail_integral_upper=Fraction(1, 10000),
        profile_gradient_linf_upper=Fraction(1),
        profile_velocity_linf_upper=Fraction(1),
        cutoff_gradient_linf_upper=Fraction(1),
        cutoff_drift_linf_upper=Fraction(1),
        periods=5,
    )
    print("INPUT CLASS: synthetic exact-rational receipts; all profile/tail bounds are assumptions")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
