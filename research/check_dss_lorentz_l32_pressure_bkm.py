"""Exact-rational receipt checker for the L(3,2) DSS pressure/BKM criterion.

Lorentz product constants are proved in the companion note.  The tensor
Calderon-Zygmund operator norm C_T is supplied as an external rational upper
receipt; this program does not certify that analytic operator bound.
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


def lorentz_l32_caccioppoli_bkm_bounds(
    *,
    profile_enstrophy_mass_lower,
    gradient_operator_l2_squared_upper,
    period,
    radius,
    l32_error_sup_upper,
    cz_pressure_operator_upper,
    combined_weak_l3_upper,
    profile_gradient_linf_upper,
    profile_velocity_linf_upper,
    cutoff_gradient_linf_upper,
    cutoff_drift_linf_upper,
    residual_l2_time_integral_upper=0,
    periods=1,
    sqrt_scale=10**9,
):
    """Compute rational Caccioppoli and per-period BKM receipts.

    The proved L(3,2)->L3 embedding receipt is 2.  The pressure pairing
    receipt is 4*C_T, where C_T is the supplied norm upper bound for the
    tensor-valued double-Riesz pressure operator on L(3/2,2).
    """
    mass = _q(profile_enstrophy_mass_lower, "profile enstrophy mass", positive=True)
    c_g = _q(gradient_operator_l2_squared_upper, "global C_G", positive=True)
    p = _q(period, "period", positive=True)
    e = _q(l32_error_sup_upper, "L(3,2) error supremum", nonnegative=True)
    c_t = _q(cz_pressure_operator_upper, "C_T", positive=True)
    mweak = _q(combined_weak_l3_upper, "combined weak-L3 bound", nonnegative=True)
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

    embedding_upper = Fraction(2)
    pressure_pairing_upper = 4 * c_t
    volume_one_third_upper = Fraction(4 * radius)
    volume_one_sixth_upper = Fraction(2 * radius)
    l3_error_upper = embedding_upper * e

    initial_l2_squared = volume_one_third_upper * l3_error_upper**2
    e2_ball = p * volume_one_third_upper * l3_error_upper**2
    e2_annulus = p * volume_one_third_upper * l3_error_upper**2
    e3_annulus = p * l3_error_upper**3
    pressure_flux = p * pressure_pairing_upper * mweak * e**2
    residual_pairing = volume_one_sixth_upper * l3_error_upper * rho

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
        raise ValueError("L(3,2) Caccioppoli budget does not clear the BKM margin")

    volume_root_upper = sqrt_upper(Fraction(88 * radius**3, 21), sqrt_scale)
    per_period_bkm_lower = margin_lower / volume_root_upper

    return {
        "lorentz_to_l3_upper": embedding_upper,
        "pressure_pairing_constant_upper": pressure_pairing_upper,
        "volume_one_third_upper": volume_one_third_upper,
        "volume_one_sixth_upper": volume_one_sixth_upper,
        "l3_error_upper": l3_error_upper,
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
    # Synthetic regression inputs only.  C_T=1 is not claimed to be a
    # certified numerical bound for the actual pressure operator.
    result = lorentz_l32_caccioppoli_bkm_bounds(
        profile_enstrophy_mass_lower=Fraction(1, 10),
        gradient_operator_l2_squared_upper=Fraction(1),
        period=Fraction(1, 2),
        radius=1,
        l32_error_sup_upper=Fraction(1, 100000),
        cz_pressure_operator_upper=Fraction(1),
        combined_weak_l3_upper=Fraction(3),
        profile_gradient_linf_upper=Fraction(1),
        profile_velocity_linf_upper=Fraction(1),
        cutoff_gradient_linf_upper=Fraction(1),
        cutoff_drift_linf_upper=Fraction(1),
        periods=5,
    )
    print("INPUT CLASS: synthetic rational regression only; no actual C_T receipt")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
