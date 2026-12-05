"""Exact-rational certificate checks for local period-error -> BKM transfer.

This checks scalar consequences of supplied bounds only. It does not
certify a Navier-Stokes profile, its positive local vorticity mass, or
the eventual local tracking-error receipt.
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
    require(
        isinstance(scale, int) and not isinstance(scale, bool) and scale >= 1,
        "scale must be a positive integer",
    )
    if value == 0:
        return Fraction(0)
    candidate = isqrt(value.numerator * scale * scale // value.denominator)
    result = Fraction(candidate, scale)
    if result * result < value:
        result = Fraction(candidate + 1, scale)
    require(result * result >= value, "square-root upper bound failed")
    return result


def local_period_error_bkm_bounds(
    mass_lower: Fraction,
    gradient_operator_l2_squared_upper: Fraction,
    period: Fraction,
    radius: int,
    period_error_upper: Fraction,
    periods: int = 1,
    sqrt_scale: int = 10**9,
) -> dict[str, Fraction | int]:
    """Certify a per-period BKM lower bound from a local error budget.

    mass_lower:
        Positive rational a_R <= A_R, the profile's local period-integrated
        vorticity mass on B_R.
    gradient_operator_l2_squared_upper:
        C_G with integral ||grad W||_op^2 <= C_G at almost every phase.
        The Hilbert-Schmidt gradient/vorticity bound is 3*C_G in 3D.
    period:
        Positive DSS similarity-time period P.
    radius:
        Positive integer R for the ball B_R.
    period_error_upper:
        Eventual uniform upper bound b_R on
        integral_{I_n} ||curl(U-W)(s)||_{L2(B_R)} ds for every sufficiently
        late complete period I_n. This is a local, time-integrated receipt;
        no global dot-H1 tracking bound is an input.
    periods:
        Number of sufficiently late periods to aggregate.

    Uses pi < 22/7, so |B_R| < 88*R^3/21. Outward rational square-root
    bounds make the returned lower bound conservative and checkable.
    """
    mass = Fraction(mass_lower)
    gradient_bound = Fraction(gradient_operator_l2_squared_upper)
    length = Fraction(period)
    error = Fraction(period_error_upper)

    require(mass > 0, "mass_lower must be positive")
    require(gradient_bound > 0, "gradient bound must be positive")
    require(length > 0, "period must be positive")
    require(error >= 0, "period error must be nonnegative")
    require(
        isinstance(radius, int) and not isinstance(radius, bool) and radius >= 1,
        "radius must be a positive integer",
    )
    require(
        isinstance(periods, int) and not isinstance(periods, bool) and periods >= 1,
        "periods must be a positive integer",
    )

    enstrophy_upper = 3 * gradient_bound
    require(
        mass <= enstrophy_upper * length,
        "mass lower bound exceeds the global enstrophy-period upper bound",
    )

    gradient_root_upper = sqrt_upper(enstrophy_upper, sqrt_scale)
    volume_root_upper = sqrt_upper(
        Fraction(88 * radius**3, 21), sqrt_scale
    )
    profile_phase_mass_lower = mass / gradient_root_upper
    residual_margin_lower = profile_phase_mass_lower - error
    require(
        residual_margin_lower > 0,
        "local period error exhausts the certified profile phase-mass lower bound",
    )

    per_period_lower = residual_margin_lower / volume_root_upper
    return {
        "enstrophy_upper": enstrophy_upper,
        "gradient_root_upper": gradient_root_upper,
        "volume_root_upper": volume_root_upper,
        "profile_phase_mass_lower": profile_phase_mass_lower,
        "period_error_upper": error,
        "residual_margin_lower": residual_margin_lower,
        "per_period_bkm_lower": per_period_lower,
        "periods": periods,
        "total_bkm_lower": periods * per_period_lower,
    }


def main() -> None:
    # Illustrative rational values only; these are not profile receipts.
    result = local_period_error_bkm_bounds(
        mass_lower=Fraction(1, 10),
        gradient_operator_l2_squared_upper=Fraction(2),
        period=Fraction(3, 5),
        radius=2,
        period_error_upper=Fraction(1, 1000),
        periods=4,
    )
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
