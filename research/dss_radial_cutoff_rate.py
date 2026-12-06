"""Exact rational coefficients for the sharp r^-1 tail cutoff bound.

The analytic proof is in DSS_RADIAL_CUTOFF_RATE_SHARPNESS_20261205.md.
Pi is factored out so all returned coefficients are exact Fractions.
"""

from fractions import Fraction


def rotation_tail_coefficient_pi(a_norm_sq: Fraction = Fraction(1)) -> Fraction:
    """Return K(a x omega)/pi for A(omega)=a x omega."""
    a_norm_sq = Fraction(a_norm_sq)
    if a_norm_sq < 0:
        raise ValueError("a_norm_sq must be nonnegative")
    l2_coefficient = Fraction(8, 3) * a_norm_sq
    angular_coefficient = Fraction(16, 3) * a_norm_sq
    return l2_coefficient + angular_coefficient


def radial_energy_enclosure_pi(
    radius: Fraction,
    a_norm_sq: Fraction = Fraction(1),
) -> tuple[Fraction, Fraction]:
    """Return exact lower/upper coefficients for I(R)/pi."""
    radius = Fraction(radius)
    a_norm_sq = Fraction(a_norm_sq)
    if radius <= 0:
        raise ValueError("radius must be positive")
    if a_norm_sq < 0:
        raise ValueError("a_norm_sq must be nonnegative")
    leading = Fraction(8) * a_norm_sq / radius
    lower = leading - Fraction(80, 9) * a_norm_sq / radius**3
    return lower, leading
