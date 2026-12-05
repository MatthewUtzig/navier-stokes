"""Exact-rational checker for the Lorentz weighted-stress-tail closure."""
from fractions import Fraction


def _q(value, name, *, positive=False, nonnegative=False):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise ValueError(f"{name} must be an exact integer or Fraction")
    result = Fraction(value)
    if positive and result <= 0:
        raise ValueError(f"{name} must be positive")
    if nonnegative and result < 0:
        raise ValueError(f"{name} must be nonnegative")
    return result


def lorentz_weight_constant_upper(radius):
    """||1_{|y|>4R}|y|^-3||_(3,1) < 429/(1120 R^2)."""
    if isinstance(radius, bool) or not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")
    return Fraction(429, 1120 * radius * radius)


def lorentz_combined_constant_upper(radius):
    """Weight, product, and L^(3/2,2)->L^(3/2,infinity) constants."""
    return lorentz_weight_constant_upper(radius) * Fraction(8, 5) * Fraction(7, 6)


def lorentz_tail_integral_upper(
    *, radius, error_lorentz_time_integral_upper,
    velocity_weak_l3_sup, profile_weak_l3_sup,
):
    """T_(n,R) <= 3/(4R^2) int ||E||_(3,2)(||U||_(3,infty)+||W||_(3,infty))."""
    if isinstance(radius, bool) or not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")
    e = _q(error_lorentz_time_integral_upper, "error Lorentz time integral", nonnegative=True)
    u = _q(velocity_weak_l3_sup, "velocity weak-L3 bound", nonnegative=True)
    w = _q(profile_weak_l3_sup, "profile weak-L3 bound", nonnegative=True)
    return Fraction(3, 4 * radius * radius) * e * (u + w)


def lorentz_tail_period_sup_upper(
    *, radius, period, error_lorentz_sup,
    velocity_weak_l3_sup, profile_weak_l3_sup,
):
    p = _q(period, "period", positive=True)
    e = _q(error_lorentz_sup, "error Lorentz supremum", nonnegative=True)
    return lorentz_tail_integral_upper(
        radius=radius,
        error_lorentz_time_integral_upper=p * e,
        velocity_weak_l3_sup=velocity_weak_l3_sup,
        profile_weak_l3_sup=profile_weak_l3_sup,
    )


def far_pressure_flux_upper(*, radius, local_l6_error_sup, tail_upper):
    r = _q(radius, "radius", positive=True)
    e = _q(local_l6_error_sup, "local L6 error", nonnegative=True)
    tail = _q(tail_upper, "weighted tail", nonnegative=True)
    return 128 * r**3 * e * tail


def far_pressure_flux_period_sup_upper(
    *, radius, local_l6_error_sup, period, error_lorentz_sup,
    velocity_weak_l3_sup, profile_weak_l3_sup,
):
    tail = lorentz_tail_period_sup_upper(
        radius=radius, period=period,
        error_lorentz_sup=error_lorentz_sup,
        velocity_weak_l3_sup=velocity_weak_l3_sup,
        profile_weak_l3_sup=profile_weak_l3_sup,
    )
    return far_pressure_flux_upper(
        radius=radius, local_l6_error_sup=local_l6_error_sup,
        tail_upper=tail,
    )


def main():
    r = 2
    tail = lorentz_tail_period_sup_upper(
        radius=r, period=3, error_lorentz_sup=Fraction(1, 2),
        velocity_weak_l3_sup=2, profile_weak_l3_sup=1,
    )
    flux = far_pressure_flux_upper(
        radius=r, local_l6_error_sup=Fraction(1, 10), tail_upper=tail
    )
    print("combined_constant:", lorentz_combined_constant_upper(r))
    print("weighted_tail_upper:", tail)
    print("far_pressure_flux_upper:", flux)


if __name__ == "__main__":
    main()
