"""Exact-rational checker for weak-profile Sobolev-absorbed DSS Caccioppoli.

This replaces local L-infinity bounds on W and grad(W) by global L6 and
operator-gradient receipts. The Sobolev constant is fixed to the proved rational upper receipt S3=1.
The tensor pressure operator norm C_T is supplied as a rational upper
receipt; this checker does not certify that analytic operator bound.
"""
from fractions import Fraction

from check_dss_lorentz_l32_pressure_bkm import sqrt_upper


def _q(value, name, *, positive=False, nonnegative=False):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise ValueError(f"{name} must be an exact integer or Fraction")
    result = Fraction(value)
    if positive and result <= 0:
        raise ValueError(f"{name} must be positive")
    if nonnegative and result < 0:
        raise ValueError(f"{name} must be nonnegative")
    return result


def weak_profile_sobolev_caccioppoli_bkm_bounds(
    *,
    profile_enstrophy_mass_lower,
    gradient_operator_l2_squared_upper,
    period,
    radius,
    l32_error_sup_upper,
    cz_pressure_operator_upper,
    combined_weak_l3_upper,
    profile_l6_norm_upper,
    cutoff_gradient_linf_upper,
    cutoff_drift_linf_upper,
    residual_l2_time_integral_upper=0,
    periods=1,
    sqrt_scale=10**9,
):
    """Return rational Caccioppoli and BKM receipts.

    No local profile L-infinity bounds for W or grad(W) are accepted.
    """
    mass = _q(profile_enstrophy_mass_lower, "profile enstrophy mass", positive=True)
    c_g = _q(gradient_operator_l2_squared_upper, "global C_G", positive=True)
    p = _q(period, "period", positive=True)
    e = _q(l32_error_sup_upper, "L(3,2) error supremum", nonnegative=True)
    c_t = _q(cz_pressure_operator_upper, "C_T", positive=True)
    mweak = _q(combined_weak_l3_upper, "combined weak-L3 bound", nonnegative=True)
    m6 = _q(profile_l6_norm_upper, "profile L6 norm bound", positive=True)
    s3 = Fraction(1)  # Aubin-Talenti sharp constant is strictly below one.
    cphi = _q(cutoff_gradient_linf_upper, "cutoff gradient bound", nonnegative=True)
    dphi = _q(cutoff_drift_linf_upper, "cutoff drift bound", nonnegative=True)
    rho = _q(residual_l2_time_integral_upper, "profile residual L2 time integral", nonnegative=True)

    if isinstance(radius, bool) or not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")
    if isinstance(periods, bool) or not isinstance(periods, int) or periods < 1:
        raise ValueError("periods must be a positive integer")
    if mass > 3 * c_g * p:
        raise ValueError("profile enstrophy mass exceeds the global Hodge-period upper bound")

    volume_one_third_upper = Fraction(4 * radius)
    volume_one_sixth_upper = Fraction(2 * radius)
    l3_error_upper = 2 * e

    initial_local_l2_squared_upper = volume_one_third_upper * l3_error_upper**2
    l2_terms = (
        4 * p * volume_one_third_upper
        * (Fraction(1, 4) + 2 * cphi**2 + dphi / 2) * e**2
    )
    profile_velocity_term = (
        4 * p * cphi * m6 * volume_one_sixth_upper * e**2
    )
    cubic_flux = p * cphi * l3_error_upper**3
    pressure_flux = 2 * p * cphi * (4 * c_t) * mweak * e**2
    residual_pairing = volume_one_sixth_upper * l3_error_upper * rho
    base_budget = l2_terms + profile_velocity_term + cubic_flux + pressure_flux + residual_pairing

    absorption_a_squared = 12 * s3**2 * p * c_g
    sqrt_three_cg_upper = sqrt_upper(3 * c_g, sqrt_scale)
    absorption_two_b = (
        8 * s3 * cphi * volume_one_sixth_upper * p * sqrt_three_cg_upper
    )
    gradient_squared_upper = (
        initial_local_l2_squared_upper
        + 2 * base_budget
        + (absorption_a_squared + absorption_two_b) * e**2
    )
    gradient_upper = sqrt_upper(gradient_squared_upper, sqrt_scale)

    profile_root_upper = sqrt_upper(3 * c_g, sqrt_scale)
    period_root_upper = sqrt_upper(2 * p, sqrt_scale)
    profile_phase_mass_lower = mass / profile_root_upper
    period_curl_error_upper = period_root_upper * gradient_upper
    bkm_margin_lower = profile_phase_mass_lower - period_curl_error_upper
    if bkm_margin_lower <= 0:
        raise ValueError("Sobolev-absorbed Caccioppoli budget does not clear the BKM margin")

    volume_root_upper = sqrt_upper(Fraction(88 * radius**3, 21), sqrt_scale)
    per_period_bkm_lower = bkm_margin_lower / volume_root_upper

    return {
        "volume_one_third_upper": volume_one_third_upper,
        "volume_one_sixth_upper": volume_one_sixth_upper,
        "l3_error_upper": l3_error_upper,
        "initial_local_l2_squared_upper": initial_local_l2_squared_upper,
        "l2_terms_upper": l2_terms,
        "profile_velocity_term_upper": profile_velocity_term,
        "cubic_flux_upper": cubic_flux,
        "pressure_flux_upper": pressure_flux,
        "residual_pairing_upper": residual_pairing,
        "base_budget_upper": base_budget,
        "sobolev_absorption_a_squared": absorption_a_squared,
        "sobolev_absorption_two_b_upper": absorption_two_b,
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
    # Synthetic regression inputs only; C_T=1 is not claimed as a certified
    # numerical operator bound for the actual pressure operator. S3=1 is proved.
    result = weak_profile_sobolev_caccioppoli_bkm_bounds(
        profile_enstrophy_mass_lower=Fraction(1, 10),
        gradient_operator_l2_squared_upper=Fraction(1),
        period=Fraction(1, 2),
        radius=1,
        l32_error_sup_upper=Fraction(1, 1000000),
        cz_pressure_operator_upper=Fraction(1),
        combined_weak_l3_upper=Fraction(3),
        profile_l6_norm_upper=Fraction(2),
        cutoff_gradient_linf_upper=Fraction(1),
        cutoff_drift_linf_upper=Fraction(1),
        periods=5,
    )
    print("INPUT CLASS: synthetic rational regression only; C_T is not certified; S3=1 is proved")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
