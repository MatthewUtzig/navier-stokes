"""Exact-rational scaling checks for the log-periodic Riesz-pressure trace lemma."""
from fractions import Fraction


def stress_remainder_decay_exponent(
    velocity_leading: int = 1, velocity_remainder: int = 3
) -> int:
    """W=O(r^-a), W-W0=O(r^-b) implies W⊗W-W0⊗W0=O(r^-(a+b))."""
    return velocity_leading + velocity_remainder


def stress_gradient_decay_exponent(
    velocity_decay: int = 1, velocity_gradient_decay: int = 2
) -> int:
    """The crude derivative bound for E is O(r^-(a+b))."""
    return velocity_decay + velocity_gradient_decay


def is_radially_l1(decay_exponent: int, dimension: int = 3) -> bool:
    """r^-alpha is integrable at infinity in R^d exactly when alpha>d."""
    return decay_exponent > dimension


def near_riesz_power(
    gradient_decay: int = 3,
    kernel_degree: int = 3,
    cutoff_power: int = 1,
) -> int:
    """Power of r from ∫_0^{1/r} r^-g |z|^(1-k) d|z|."""
    # Radial volume contributes |z|^(d-1), with d=3 and kernel |z|^-3.
    radial_exponent = 1 - kernel_degree + 2
    integral_power = radial_exponent + 1
    return -gradient_decay - cutoff_power * integral_power


def middle_riesz_decay_exponent(stress_decay: int = 4) -> int:
    """Absorb the logarithm using log(r)<=r: r^-alpha log(r)=O(r^-(alpha-1))."""
    return stress_decay - 1


def scaled_trace_increment_power(pressure_decay: int = 3, scale_power: int = 2) -> int:
    """Q=O(r^-gamma) gives r^2 Q increments O(r^-(gamma-2))."""
    return pressure_decay - scale_power


def geometric_trace_error_factor(lam: int | str | Fraction) -> Fraction:
    """Sum_{k>=0} (lambda^-k)/r = factor/r, for lambda>1."""
    value = lam if isinstance(lam, Fraction) else Fraction(lam)
    if value <= 1:
        raise ValueError("dilation factor must exceed one")
    return Fraction(1, 1) / (1 - Fraction(1, 1) / value)


def pressure_trace_error_power(
    scaled_increment_power: int = 1, scale_power: int = 2
) -> int:
    """An O(r^-a) error in r^2 Q is O(r^-(a+2)) in Q."""
    return scaled_increment_power + scale_power
