"""Exact-rational L6-tracking to local Caccioppoli/BKM receipt checker.

All inputs are exact rational upper/lower receipts. This verifies only the
algebraic sufficient condition; it does not prove the PDE estimates or the
Calderon-Zygmund operator bound supplied as an input.
"""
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
    value = _q(value, "square-root input", nonnegative=True)
    if isinstance(scale, bool) or not isinstance(scale, int) or scale < 1:
        raise ValueError("scale must be a positive integer")
    if value == 0:
        return Fraction(0)
    candidate = isqrt(value.numerator * scale * scale // value.denominator)
    result = Fraction(candidate, scale)
    if result * result < value:
        result = Fraction(candidate + 1, scale)
    if result * result < value:
        raise ValueError("outward square-root rounding failed")
    return result


def geometric_upper_receipts(radius):
    """Return conservative bounds for |B_(2R)| powers, for integer R>=1."""
    if isinstance(radius, bool) or not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")
    return {
        "volume_two_thirds_upper": Fraction(16 * radius * radius),
        "volume_one_third_upper": Fraction(4 * radius),
        "volume_one_half_upper": Fraction(6 * radius * radius),
    }


def l6_tracking_caccioppoli_bkm_bounds(
    *,
    profile_enstrophy_mass_lower,
    gradient_operator_l2_squared_upper,
    period,
    radius,
    l6_error_sup_upper,
    combined_solution_profile_l6_upper,
    pressure_operator_l3_upper,
    profile_gradient_linf_upper,
    profile_velocity_linf_upper,
    cutoff_gradient_linf_upper,
    cutoff_drift_linf_upper,
    residual_l2_time_integral_upper=0,
    periods=1,
    sqrt_scale=10**9,
):
    """Compute local gradient and per-period BKM lower receipts.

    combined_solution_profile_l6_upper bounds
        sup_s (||U(s)||_6 + ||W(s)||_6)
    on the period. pressure_operator_l3_upper bounds the whole-space
    tensor-to-scalar pressure map L3(R3;R^(3x3)) -> L3(R3).

    residual_l2_time_integral_upper bounds
        integral_I ||R_W(s)||_{L2(B_(2R))} ds.
    For an exact profile this input is zero.
    """
    mass = _q(profile_enstrophy_mass_lower, "profile enstrophy mass", positive=True)
    c_g = _q(gradient_operator_l2_squared_upper, "global C_G", positive=True)
    p = _q(period, "period", positive=True)
    e = _q(l6_error_sup_upper, "L6 error supremum", nonnegative=True)
    m6 = _q(combined_solution_profile_l6_upper, "combined L6 bound", nonnegative=True)
    cp = _q(pressure_operator_l3_upper, "pressure L3 operator bound", positive=True)
    gamma = _q(profile_gradient_linf_upper, "profile gradient bound", nonnegative=True)
    mw = _q(profile_velocity_linf_upper, "profile local velocity bound", nonnegative=True)
    cphi = _q(cutoff_gradient_linf_upper, "cutoff gradient bound", nonnegative=True)
    dphi = _q(cutoff_drift_linf_upper, "cutoff drift bound", nonnegative=True)
    rho = _q(residual_l2_time_integral_upper, "profile residual L2 time integral", nonnegative=True)

    if isinstance(radius, bool) or not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")
    if isinstance(periods, bool) or not isinstance(periods, int) or periods < 1:
        raise ValueError("periods must be a positive integer")
    if mass > 3 * c_g * p:
        raise ValueError("profile enstrophy mass exceeds the global Hodge-period upper bound")

    volume = geometric_upper_receipts(radius)
    v23 = volume["volume_two_thirds_upper"]
    v13 = volume["volume_one_third_upper"]
    v12 = volume["volume_one_half_upper"]

    initial_l2_squared = v23 * e * e
    e2_ball = p * v23 * e * e
    e2_annulus = p * v23 * e * e
    e3_annulus = p * v12 * e**3
    pressure_flux = p * v12 * cp * m6 * e * e
    residual_pairing = v13 * e * rho

    ball_coefficient = Fraction(1, 4) + gamma
    annulus_l2_coefficient = 2 * cphi * cphi + cphi * mw + dphi / 2
    budget = (
        ball_coefficient * e2_ball
        + annulus_l2_coefficient * e2_annulus
        + cphi * e3_annulus
        + 2 * cphi * pressure_flux
        + residual_pairing
    )
    gradient_squared_upper = initial_l2_squared + 2 * budget
    gradient_upper = sqrt_upper(gradient_squared_upper, sqrt_scale)

    profile_root_upper = sqrt_upper(3 * c_g, sqrt_scale)
    period_root_upper = sqrt_upper(2 * p, sqrt_scale)
    profile_phase_mass_lower = mass / profile_root_upper
    period_curl_error_upper = period_root_upper * gradient_upper
    margin_lower = profile_phase_mass_lower - period_curl_error_upper
    if margin_lower <= 0:
        raise ValueError("L6 Caccioppoli budget does not clear the BKM margin")

    volume_root_upper = sqrt_upper(Fraction(88 * radius**3, 21), sqrt_scale)
    per_period_bkm_lower = margin_lower / volume_root_upper

    return {
        "volume_receipts": volume,
        "initial_local_l2_squared_upper": initial_l2_squared,
        "annular_cubic_flux_upper": e3_annulus,
        "pressure_error_flux_upper": pressure_flux,
        "profile_residual_pairing_upper": residual_pairing,
        "caccioppoli_budget_upper": budget,
        "gradient_squared_upper": gradient_squared_upper,
        "gradient_spacetime_error_upper": gradient_upper,
        "profile_phase_mass_lower": profile_phase_mass_lower,
        "period_curl_error_upper": period_curl_error_upper,
        "bkm_margin_lower": margin_lower,
        "per_period_bkm_lower": per_period_bkm_lower,
        "periods": periods,
        "total_bkm_lower": periods * per_period_bkm_lower,
    }


def main():
    result = l6_tracking_caccioppoli_bkm_bounds(
        profile_enstrophy_mass_lower=Fraction(1, 10),
        gradient_operator_l2_squared_upper=Fraction(1),
        period=Fraction(1, 2),
        radius=1,
        l6_error_sup_upper=Fraction(1, 100000),
        combined_solution_profile_l6_upper=Fraction(3),
        pressure_operator_l3_upper=Fraction(3),
        profile_gradient_linf_upper=Fraction(1),
        profile_velocity_linf_upper=Fraction(1),
        cutoff_gradient_linf_upper=Fraction(1),
        cutoff_drift_linf_upper=Fraction(1),
        periods=5,
    )
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
