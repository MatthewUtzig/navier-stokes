"""Exact-rational checks for the weak-profile -> BKM transfer.

This checks only scalar consequences of supplied bounds. It does not certify
a weak DSS profile, the positive local vorticity mass, the PDE tracking
estimate, or a Navier-Stokes solution.
"""

from fractions import Fraction
from math import isqrt


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sqrt_upper(value: Fraction, scale: int = 10**9) -> Fraction:
    """Return rational q >= sqrt(value), with denominator scale."""
    value = Fraction(value)
    require(value >= 0, "square-root input must be nonnegative")
    require(isinstance(scale, int) and not isinstance(scale, bool) and scale >= 1,
            "scale must be a positive integer")
    if value == 0:
        return Fraction(0)

    scaled_square = value.numerator * scale * scale
    candidate = isqrt(scaled_square // value.denominator)
    result = Fraction(candidate, scale)
    if result * result < value:
        candidate += 1
        result = Fraction(candidate, scale)
    require(result * result >= value, "square-root upper bound failed")
    return result


def weak_profile_bkm_bounds(
    mass_lower: Fraction,
    gradient_operator_l2_squared_upper: Fraction,
    period: Fraction,
    radius: int,
    late_tracking_error_upper: Fraction,
    periods: int = 1,
    sqrt_scale: int = 10**9,
) -> dict[str, Fraction | int]:
    """Certify a conservative per-period BKM lower bound.

    Inputs:
      mass_lower:
        Positive rational a_R <= A_R, where
        A_R = integral_0^P integral_{B_R} |curl W|^2 dy ds.
      gradient_operator_l2_squared_upper:
        C_G with integral_R3 ||G(s,y)||_op^2 dy <= C_G.
        The Hilbert-Schmidt gradient bound is 3*C_G in dimension three.
      period:
        Positive DSS similarity-time period P.
      radius:
        Positive integer R for the ball B_R.
      late_tracking_error_upper:
        Uniform tail bound delta_* >= ||grad(U-W)(s)||_2 for all
        sufficiently late s, using the Hilbert-Schmidt gradient norm.
      periods:
        Number of complete late similarity periods to aggregate.

    Uses pi < 22/7, hence |B_R| < 88 R^3 / 21. If
        delta_* <= a_R / (2 P sqrt(3 C_G)),
    then every sufficiently late complete period contributes at least
        a_R / (2 sqrt(3 C_G) sqrt(|B_R|))
    to the BKM integral. Rational square-root upper bounds make the
    returned lower bound conservative and exactly checkable.
    """
    mass = Fraction(mass_lower)
    gradient_bound = Fraction(gradient_operator_l2_squared_upper)
    length = Fraction(period)
    tracking = Fraction(late_tracking_error_upper)

    require(mass > 0, "mass_lower must be positive")
    require(gradient_bound > 0, "gradient bound must be positive")
    require(length > 0, "period must be positive")
    require(tracking >= 0, "tracking error must be nonnegative")
    require(
        isinstance(radius, int) and not isinstance(radius, bool) and radius >= 1,
        "radius must be a positive integer",
    )
    require(
        isinstance(periods, int) and not isinstance(periods, bool) and periods >= 1,
        "periods must be a positive integer",
    )

    # From |grad W|_HS^2 <= 3 ||G||_op^2, the local enstrophy
    # is bounded by 3*C_G at almost every phase.
    enstrophy_upper = 3 * gradient_bound
    require(
        mass <= enstrophy_upper * length,
        "mass lower bound exceeds the global enstrophy-period upper bound",
    )

    gradient_root_upper = sqrt_upper(enstrophy_upper, sqrt_scale)
    volume_squared_upper = Fraction(88 * radius**3, 21)
    volume_root_upper = sqrt_upper(volume_squared_upper, sqrt_scale)

    tracking_tolerance = mass / (2 * length * gradient_root_upper)
    require(
        tracking <= tracking_tolerance,
        "late tracking error exceeds the sufficient BKM-transfer tolerance",
    )

    phase_vorticity_mass_lower = mass / gradient_root_upper
    per_period_lower = mass / (2 * gradient_root_upper * volume_root_upper)
    total_lower = periods * per_period_lower

    return {
        "enstrophy_upper": enstrophy_upper,
        "gradient_root_upper": gradient_root_upper,
        "volume_root_upper": volume_root_upper,
        "phase_vorticity_mass_lower": phase_vorticity_mass_lower,
        "tracking_tolerance": tracking_tolerance,
        "per_period_bkm_lower": per_period_lower,
        "periods": periods,
        "total_bkm_lower": total_lower,
    }


def scalar_phase_average_square_check(
    enstrophy_value: Fraction, enstrophy_cap: Fraction
) -> bool:
    """Check sqrt(e) >= e/sqrt(M) by its equivalent squared inequality."""
    e = Fraction(enstrophy_value)
    cap = Fraction(enstrophy_cap)
    require(cap > 0, "enstrophy cap must be positive")
    require(0 <= e <= cap, "enstrophy value must lie in [0, cap]")
    return e * e <= cap * e


def main() -> None:
    # Illustrative rational inputs only; these are not certified profile data.
    result = weak_profile_bkm_bounds(
        mass_lower=Fraction(1, 10),
        gradient_operator_l2_squared_upper=Fraction(2),
        period=Fraction(3, 5),
        radius=2,
        late_tracking_error_upper=Fraction(0),
        periods=4,
    )
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
