"""Exact-rational local Caccioppoli-to-BKM sufficient-condition checker.

The checker verifies scalar consequences of supplied analytic receipts.
It does not certify a DSS profile, a pressure estimate, a PDE solution, or
the smallness of any input receipt.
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
    """Return rational q >= sqrt(value), with denominator scale."""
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


def local_caccioppoli_bkm_bounds(
    *,
    profile_enstrophy_mass_lower,
    gradient_operator_l2_squared_upper,
    period,
    radius,
    initial_local_l2_squared_upper,
    profile_gradient_linf_upper,
    profile_velocity_linf_upper,
    cutoff_gradient_linf_upper,
    cutoff_drift_linf_upper,
    error_l2_ball_time_integral_upper,
    error_l2_annulus_time_integral_upper,
    error_l3_annulus_cubed_time_integral_upper,
    pressure_error_flux_time_integral_upper,
    residual_error_pairing_time_integral_upper,
    periods=1,
    sqrt_scale=10**9,
):
    """Compute a conservative local-gradient and per-period BKM bound.

    profile_enstrophy_mass_lower is a lower bound for
        integral_I ||curl W(s)||_{L2(B_R)}**2 ds.
    gradient_operator_l2_squared_upper is the global C_G with
        integral_{R^3} |grad W(s)|_op**2 <= C_G
    for almost every similarity phase. The global homogeneous Hodge identity
    and div W = 0 imply integral_{R^3} |curl W|^2 <= 3*C_G; restricting
    vorticity to B_R preserves this upper bound.

    All time-integrated error arguments are upper bounds for the quantities
    named in the Caccioppoli note. The returned estimate is conditional on
    those analytic receipts being valid.
    """
    mass = _q(profile_enstrophy_mass_lower, "profile enstrophy mass", positive=True)
    c_g = _q(gradient_operator_l2_squared_upper, "C_G", positive=True)
    p = _q(period, "period", positive=True)
    initial = _q(initial_local_l2_squared_upper, "initial local L2 squared", nonnegative=True)
    gamma = _q(profile_gradient_linf_upper, "profile gradient bound", nonnegative=True)
    m_w = _q(profile_velocity_linf_upper, "profile velocity bound", nonnegative=True)
    c_phi = _q(cutoff_gradient_linf_upper, "cutoff gradient bound", nonnegative=True)
    d_phi = _q(cutoff_drift_linf_upper, "cutoff drift bound", nonnegative=True)
    e2_ball = _q(error_l2_ball_time_integral_upper, "ball L2 error integral", nonnegative=True)
    e2_annulus = _q(error_l2_annulus_time_integral_upper, "annulus L2 error integral", nonnegative=True)
    e3_annulus = _q(error_l3_annulus_cubed_time_integral_upper, "annulus L3 cubed integral", nonnegative=True)
    pressure_flux = _q(pressure_error_flux_time_integral_upper, "pressure-error flux", nonnegative=True)
    residual_pairing = _q(residual_error_pairing_time_integral_upper, "residual-error pairing", nonnegative=True)

    if isinstance(radius, bool) or not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")
    if isinstance(periods, bool) or not isinstance(periods, int) or periods < 1:
        raise ValueError("periods must be a positive integer")
    if mass > 3 * c_g * p:
        raise ValueError("profile enstrophy mass exceeds the phasewise enstrophy-period upper bound")

    # Equation (4.1): every term is a nonnegative upper receipt.
    ball_coefficient = Fraction(1, 4) + gamma
    annulus_l2_coefficient = 2 * c_phi * c_phi + c_phi * m_w + d_phi / 2
    budget = (
        ball_coefficient * e2_ball
        + annulus_l2_coefficient * e2_annulus
        + c_phi * e3_annulus
        + 2 * c_phi * pressure_flux
        + residual_pairing
    )

    # Equation (4.2): G_n^2 <= initial + 2 B_n.
    gradient_squared_upper = initial + 2 * budget
    gradient_upper = sqrt_upper(gradient_squared_upper, sqrt_scale)

    # Local BKM transfer: L_R = A_R/sqrt(3 C_G), eta_n <= sqrt(2P) G_n.
    enstrophy_root_upper = sqrt_upper(3 * c_g, sqrt_scale)
    period_root_upper = sqrt_upper(2 * p, sqrt_scale)
    profile_phase_mass_lower = mass / enstrophy_root_upper
    period_curl_error_upper = period_root_upper * gradient_upper
    residual_margin_lower = profile_phase_mass_lower - period_curl_error_upper
    if residual_margin_lower <= 0:
        raise ValueError("Caccioppoli gradient budget exhausts the profile phase-mass margin")

    # |B_R| < 88 R^3/21, hence this is an upper bound for sqrt(|B_R|).
    volume_root_upper = sqrt_upper(Fraction(88 * radius**3, 21), sqrt_scale)
    per_period_bkm_lower = residual_margin_lower / volume_root_upper

    return {
        "caccioppoli_budget_upper": budget,
        "gradient_squared_upper": gradient_squared_upper,
        "gradient_spacetime_error_upper": gradient_upper,
        "enstrophy_root_upper": enstrophy_root_upper,
        "period_root_upper": period_root_upper,
        "profile_phase_mass_lower": profile_phase_mass_lower,
        "period_curl_error_upper": period_curl_error_upper,
        "residual_margin_lower": residual_margin_lower,
        "volume_root_upper": volume_root_upper,
        "per_period_bkm_lower": per_period_bkm_lower,
        "periods": periods,
        "total_bkm_lower": periods * per_period_bkm_lower,
    }


def scaling_obstruction_exponents(epsilon):
    """Return exact concentration exponents for 0 < epsilon < 1/2."""
    eps = _q(epsilon, "epsilon", positive=True)
    if eps >= Fraction(1, 2):
        raise ValueError("epsilon must be strictly below one half")
    return {
        "l2_squared_exponent": -1 + 2 * eps,
        "gradient_l2_squared_exponent": 1 + 2 * eps,
        "l3_cubed_exponent": 3 * eps,
    }


def rigid_rotation_sharpness_witness():
    """Show the sharp pointwise/local spectral-norm curl factor is four.

    For A = [[0,-1,0],[1,0,0],[0,0,0]], A^T A = diag(1,1,0),
    while curl of the associated linear field has squared magnitude 4.
    This does not contradict the global factor three used by the BKM checker:
    that sharper integrated bound uses the global Hodge identity and div W=0.
    """
    return {
        "gradient_operator_norm_squared": Fraction(1),
        "curl_squared": Fraction(4),
        "ratio": Fraction(4),
    }


def main():
    result = local_caccioppoli_bkm_bounds(
        profile_enstrophy_mass_lower=Fraction(1, 10),
        gradient_operator_l2_squared_upper=Fraction(2),
        period=Fraction(3, 5),
        radius=2,
        initial_local_l2_squared_upper=Fraction(1, 10**6),
        profile_gradient_linf_upper=Fraction(1, 2),
        profile_velocity_linf_upper=Fraction(1),
        cutoff_gradient_linf_upper=Fraction(1),
        cutoff_drift_linf_upper=Fraction(1),
        error_l2_ball_time_integral_upper=Fraction(1, 10**6),
        error_l2_annulus_time_integral_upper=Fraction(1, 10**6),
        error_l3_annulus_cubed_time_integral_upper=Fraction(1, 10**6),
        pressure_error_flux_time_integral_upper=Fraction(1, 10**6),
        residual_error_pairing_time_integral_upper=Fraction(1, 10**6),
        periods=4,
    )
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
