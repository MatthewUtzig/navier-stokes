"""Exact-rational audit of the Sobolev-absorbed DSS energy coefficient.

The local energy identity leaves one half of the weighted gradient integral
after the cutoff cross-term is absorbed. This checker verifies the resulting
periodwise coefficient and its conservative expanded receipt.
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
    """Smallest multiple of 1/scale known to be >= sqrt(value)."""
    q = _q(value, "radicand", nonnegative=True)
    if isinstance(scale, bool) or not isinstance(scale, int) or scale < 1:
        raise ValueError("scale must be a positive integer")
    scaled_num = q.numerator * scale * scale
    floor_root = isqrt(scaled_num // q.denominator)
    if floor_root * floor_root * q.denominator < scaled_num:
        floor_root += 1
    return Fraction(floor_root, scale)


def corrected_gradient_budget(
    *, initial_energy_upper, base_budget_upper,
    absorption_a_squared_upper, residual_b_upper, error_upper,
):
    """Bound G^2 from (1/2)G^2 <= (1/2)E0+B0+a*e*G+b*e^2."""
    e0 = _q(initial_energy_upper, "initial energy", nonnegative=True)
    b0 = _q(base_budget_upper, "base budget", nonnegative=True)
    a2 = _q(absorption_a_squared_upper, "a squared", nonnegative=True)
    b = _q(residual_b_upper, "b", nonnegative=True)
    e = _q(error_upper, "error", nonnegative=True)
    return 2 * e0 + 4 * b0 + 4 * (a2 + b) * e * e


def expanded_corrected_receipt(
    *, period, radius, error_upper, gradient_operator_l2_squared_upper,
    cutoff_gradient_upper, cutoff_drift_upper, profile_l6_upper,
    pressure_operator_upper, combined_weak_l3_upper,
    residual_l2_time_integral_upper=0, sobolev_upper=1, sqrt_scale=10**9,
):
    """Return exact-rational expanded Caccioppoli and BKM-relevant receipts."""
    p = _q(period, "period", positive=True)
    cg = _q(gradient_operator_l2_squared_upper, "C_G", positive=True)
    e = _q(error_upper, "error", nonnegative=True)
    cphi = _q(cutoff_gradient_upper, "cutoff gradient", nonnegative=True)
    dphi = _q(cutoff_drift_upper, "cutoff drift", nonnegative=True)
    m6 = _q(profile_l6_upper, "profile L6", positive=True)
    ct = _q(pressure_operator_upper, "pressure operator", nonnegative=True)
    mweak = _q(combined_weak_l3_upper, "weak-L3 bound", nonnegative=True)
    rho = _q(residual_l2_time_integral_upper, "residual", nonnegative=True)
    s3 = _q(sobolev_upper, "Sobolev constant", positive=True)
    if isinstance(radius, bool) or not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")

    volume_one_third_upper = Fraction(4 * radius)
    volume_one_sixth_upper = Fraction(2 * radius)
    initial = 4 * volume_one_third_upper * e * e
    l2_terms = (
        4 * p * volume_one_third_upper
        * (Fraction(1, 4) + 2 * cphi * cphi + dphi / 2) * e * e
    )
    profile_velocity = 4 * p * cphi * m6 * volume_one_sixth_upper * e * e
    cubic_flux = 8 * p * cphi * e**3
    pressure_flux = 8 * p * cphi * ct * mweak * e * e
    residual_pairing = 2 * volume_one_sixth_upper * e * rho
    base = l2_terms + profile_velocity + cubic_flux + pressure_flux + residual_pairing

    a_squared = 12 * s3 * s3 * p * cg
    sqrt_three_cg = sqrt_upper(3 * cg, sqrt_scale)
    b = 4 * s3 * cphi * volume_one_sixth_upper * p * sqrt_three_cg
    direct = corrected_gradient_budget(
        initial_energy_upper=initial,
        base_budget_upper=base,
        absorption_a_squared_upper=a_squared,
        residual_b_upper=b,
        error_upper=e,
    )

    lam = (
        32 * radius
        + 64 * p * radius * (Fraction(1, 4) + 2 * cphi * cphi + dphi / 2)
        + 32 * p * cphi * m6 * radius
        + 32 * p * cphi * ct * mweak
        + 48 * s3 * s3 * p * cg
        + 32 * s3 * cphi * radius * p * sqrt_three_cg
    )
    cubic_coefficient = 32 * p * cphi
    residual_coefficient = 16 * radius
    expanded = lam * e * e + cubic_coefficient * e**3 + residual_coefficient * e * rho
    if direct != expanded:
        raise AssertionError("direct and expanded corrected receipts disagree")

    return {
        "initial_energy_upper": initial,
        "base_budget_upper": base,
        "absorption_a_squared": a_squared,
        "absorption_b_upper": b,
        "corrected_gradient_squared_upper": direct,
        "lambda_corrected": lam,
        "cubic_coefficient": cubic_coefficient,
        "residual_coefficient": residual_coefficient,
        "expanded_gradient_squared_upper": expanded,
        "sqrt_three_cg_upper": sqrt_three_cg,
    }
def main():
    result = expanded_corrected_receipt(
        period=Fraction(1, 2),
        radius=1,
        error_upper=Fraction(1, 10**6),
        gradient_operator_l2_squared_upper=Fraction(1),
        cutoff_gradient_upper=Fraction(1),
        cutoff_drift_upper=Fraction(1),
        profile_l6_upper=Fraction(2),
        pressure_operator_upper=Fraction(1),
        combined_weak_l3_upper=Fraction(3),
        residual_l2_time_integral_upper=Fraction(1, 100),
    )
    print("INPUT CLASS: synthetic exact-rational regression; pressure norm is not certified")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
