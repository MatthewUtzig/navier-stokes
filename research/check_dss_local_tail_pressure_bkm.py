"""Exact-rational checker for the local-plus-tail DSS pressure budget."""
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


def local_tail_pressure_caccioppoli_bkm_bounds(
    *,
    profile_enstrophy_mass_lower,
    gradient_operator_l2_squared_upper,
    period,
    radius,
    local_l6_error_sup_upper,
    local_combined_l6_upper,
    pressure_operator_l3_upper,
    far_stress_rminus2_upper,
    profile_gradient_linf_upper,
    profile_velocity_linf_upper,
    cutoff_gradient_linf_upper,
    cutoff_drift_linf_upper,
    residual_l2_time_integral_upper=0,
    periods=1,
    sqrt_scale=10**9,
):
    """Return exact-rational budget receipts.

    far_stress_rminus2_upper is C_F in |U tensor U-W tensor W| <= C_F/r^2
    outside B_(4R), uniformly on the similarity period.
    """
    mass = _q(profile_enstrophy_mass_lower, "profile enstrophy mass", positive=True)
    c_g = _q(gradient_operator_l2_squared_upper, "global C_G", positive=True)
    p = _q(period, "period", positive=True)
    e = _q(local_l6_error_sup_upper, "local L6 error", nonnegative=True)
    m6 = _q(local_combined_l6_upper, "local combined L6 bound", nonnegative=True)
    cp3 = _q(pressure_operator_l3_upper, "L3 pressure operator bound", positive=True)
    cf = _q(far_stress_rminus2_upper, "far stress r^-2 coefficient", nonnegative=True)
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
        raise ValueError("profile enstrophy mass exceeds global Hodge-period upper bound")

    initial_l2_squared = 16 * radius**2 * e**2
    e2_ball = p * 16 * radius**2 * e**2
    e2_annulus = p * 16 * radius**2 * e**2
    e3_annulus = p * 6 * radius**2 * e**3
    pressure_near = p * 6 * radius**2 * cp3 * m6 * e**2
    pressure_far = p * Fraction(352, 7) * cf * radius * e
    residual_pairing = 4 * radius * e * rho

    ball_coefficient = Fraction(1, 4) + gamma
    annulus_l2_coefficient = 2 * cphi * cphi + cphi * mw + dphi / 2
    budget = (
        ball_coefficient * e2_ball
        + annulus_l2_coefficient * e2_annulus
        + cphi * e3_annulus
        + 2 * cphi * (pressure_near + pressure_far)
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
        raise ValueError("local-plus-tail Caccioppoli budget does not clear BKM margin")

    volume_root_upper = sqrt_upper(Fraction(88 * radius**3, 21), sqrt_scale)
    per_period_bkm_lower = margin_lower / volume_root_upper

    return {
        "initial_local_l2_squared_upper": initial_l2_squared,
        "annular_cubic_flux_upper": e3_annulus,
        "near_pressure_flux_upper": pressure_near,
        "far_pressure_flux_upper": pressure_far,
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
    result = local_tail_pressure_caccioppoli_bkm_bounds(
        profile_enstrophy_mass_lower=Fraction(1, 10),
        gradient_operator_l2_squared_upper=Fraction(1),
        period=Fraction(1, 2),
        radius=1,
        local_l6_error_sup_upper=Fraction(1, 100000),
        local_combined_l6_upper=Fraction(3),
        pressure_operator_l3_upper=Fraction(3),
        far_stress_rminus2_upper=Fraction(1),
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
