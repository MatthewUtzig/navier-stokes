#!/usr/bin/env python3
"""Proof-grade rational interval gate for the residual Betchov strain floor.

No floating point, Arb, FLINT, NumPy, or external dependencies are used.
All input enclosures and output bounds are exact Fractions.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import isqrt


@dataclass(frozen=True)
class GateResult:
    status: str
    eta_lower: Fraction
    eta_upper: Fraction
    threshold_squared_lower: Fraction | None
    threshold_squared_upper: Fraction | None
    explanation: str


def sqrt_bounds(value: Fraction, bits: int = 192) -> tuple[Fraction, Fraction]:
    """Return exact dyadic L,U with L <= sqrt(value) <= U."""
    value = Fraction(value)
    if value < 0:
        raise ValueError("square-root input must be nonnegative")
    if bits < 8:
        raise ValueError("bits must be at least 8")
    if value == 0:
        return Fraction(0), Fraction(0)
    scale = 1 << bits
    k = isqrt((value.numerator * scale * scale) // value.denominator)
    lower = Fraction(k, scale)
    if lower * lower == value:
        return lower, lower
    upper = Fraction(k + 1, scale)
    assert lower * lower < value < upper * upper
    return lower, upper


def atan_bounds(x: Fraction, terms: int = 48) -> tuple[Fraction, Fraction]:
    """Alternating-series enclosure for atan(x), for 0 <= x <= 1."""
    x = Fraction(x)
    if not 0 <= x <= 1 or terms < 1:
        raise ValueError("require 0 <= x <= 1 and terms >= 1")
    total = Fraction(0)
    for n in range(terms):
        term = x ** (2 * n + 1) / (2 * n + 1)
        total += term if n % 2 == 0 else -term
    next_term = x ** (2 * terms + 1) / (2 * terms + 1)
    if terms % 2 == 0:
        return total, total + next_term
    return total - next_term, total


def pi_bounds(terms: int = 48) -> tuple[Fraction, Fraction]:
    """Machin formula: pi = 16 atan(1/5) - 4 atan(1/239)."""
    a_lo, a_hi = atan_bounds(Fraction(1, 5), terms)
    b_lo, b_hi = atan_bounds(Fraction(1, 239), terms)
    lower = 16 * a_lo - 4 * b_hi
    upper = 16 * a_hi - 4 * b_lo
    assert lower < upper
    return lower, upper


def residual_floor_bounds(
    nu: Fraction, eta: Fraction, bits: int = 192
) -> tuple[Fraction, Fraction]:
    """Bound F(nu,eta) using its positive rationalized formula."""
    nu, eta = Fraction(nu), Fraction(eta)
    if nu <= 0 or eta < 0 or eta * eta >= nu:
        raise ValueError("require nu > 0 and 0 <= eta < sqrt(nu)")
    root_lo, root_hi = sqrt_bounds(eta * eta + 3 * nu, bits)
    numerator = 27 * nu * (nu - eta * eta) ** 2
    tail = eta * (9 * nu - eta * eta)
    denominator_lower = root_lo**3 + tail
    denominator_upper = root_hi**3 + tail
    if denominator_lower <= 0:
        raise ArithmeticError("nonpositive rationalized denominator")
    lower = numerator / denominator_upper
    upper = numerator / denominator_lower
    assert 0 < lower <= upper
    return lower, upper


def certificate_residual_upper(
    delta: Fraction, b_star: Fraction, beta_norm: Fraction
) -> Fraction:
    """Bound the unforced solenoidal residual by delta + b_star*|beta^a|."""
    delta, b_star, beta_norm = map(Fraction, (delta, b_star, beta_norm))
    if delta < 0 or b_star < 0 or beta_norm < 0:
        raise ValueError("certificate residual bounds must be nonnegative")
    return delta + b_star * beta_norm


def appendix_b_profile_bounds(
    epsilon: Fraction,
    w_star: Fraction,
    C_a: Fraction,
    bits: int = 192,
    pi_terms: int = 48,
) -> tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]:
    """Derive B and X_* enclosures from certificate conditions (7.8), (7.28).

    The certificate gives B=||grad W^a||_H^2 > 4 epsilon^2/w_star.
    Its uniform pointwise decay gives B <= X_*^2 <= (4*pi/3) C_a^2.
    Also X_*^2 >= B, so sqrt(B_lower) is a valid lower bound for X_*.
    """
    epsilon, w_star, C_a = map(Fraction, (epsilon, w_star, C_a))
    if epsilon <= 0 or w_star <= 0 or C_a <= 0:
        raise ValueError("require epsilon, w_star, and C_a to be positive")
    B_lower = 4 * epsilon * epsilon / w_star
    _, pi_upper = pi_bounds(pi_terms)
    B_upper = 4 * pi_upper * C_a * C_a / 3
    if B_lower > B_upper:
        raise ValueError("certificate constants give inconsistent enstrophy bounds")
    X_lower, _ = sqrt_bounds(B_lower, bits)
    _, X_upper = sqrt_bounds(B_upper, bits)
    return (B_lower, B_upper), (X_lower, X_upper)


def appendix_b_required_Ca_squared_lower(
    *,
    nu_lower: Fraction,
    delta: Fraction,
    b_star: Fraction,
    beta_norm: Fraction,
    epsilon: Fraction,
    w_star: Fraction,
    bits: int = 192,
    pi_terms: int = 48,
) -> Fraction | None:
    """Return a rigorous lower bound for C_a^2, or None outside the floor regime.

    Combining X_*^2 <= (4*pi/3) C_a^2 with
    X_*^2 >= 16*pi^2 F(nu, eta) cancels one common factor of pi:
        C_a^2 >= 12*pi*F(nu, eta).
    The certificate scalars give eta <= eta_upper, and F increases in nu
    and decreases in eta, so 12*pi_lower*F_lower is a necessary lower bound.
    """
    nu_lower, epsilon, w_star = map(Fraction, (nu_lower, epsilon, w_star))
    if nu_lower <= 0 or epsilon <= 0 or w_star <= 0:
        raise ValueError("require nu_lower, epsilon, and w_star to be positive")
    residual_upper = certificate_residual_upper(delta, b_star, beta_norm)
    B_lower = 4 * epsilon * epsilon / w_star
    sqrt_B_lower, _ = sqrt_bounds(B_lower, bits)
    eta_upper = residual_upper / sqrt_B_lower
    if eta_upper * eta_upper >= nu_lower:
        return None
    f_lower, _ = residual_floor_bounds(nu_lower, eta_upper, bits)
    pi_lower, _ = pi_bounds(pi_terms)
    return 12 * pi_lower * f_lower


def evaluate_appendix_b_gate(
    *,
    nu: tuple[Fraction, Fraction],
    delta: Fraction,
    b_star: Fraction,
    beta_norm: Fraction,
    epsilon: Fraction,
    w_star: Fraction,
    C_a: Fraction,
    bits: int = 192,
    pi_terms: int = 48,
) -> GateResult:
    """Evaluate the Betchov gate from Appendix B scalar certificate bounds."""
    residual_upper = certificate_residual_upper(delta, b_star, beta_norm)
    enstrophy, peak_strain = appendix_b_profile_bounds(
        epsilon, w_star, C_a, bits=bits, pi_terms=pi_terms
    )
    return evaluate_gate(
        nu=nu,
        residual_l2=(Fraction(0), residual_upper),
        enstrophy=enstrophy,
        peak_strain=peak_strain,
        bits=bits,
        pi_terms=pi_terms,
    )


def evaluate_certificate_gate(
    *,
    nu: tuple[Fraction, Fraction],
    delta: Fraction,
    b_star: Fraction,
    beta_norm: Fraction,
    enstrophy: tuple[Fraction, Fraction],
    peak_strain: tuple[Fraction, Fraction],
    bits: int = 192,
    pi_terms: int = 48,
) -> GateResult:
    """Apply the gate using certificate data from equations (7.9)-(7.10).

    Since the approximate-profile equation is modulo gradients, the Betchov
    pairing sees only the Leray projection. Orthogonal projection is a
    contraction, so ||P R_a||_H <= ||F_a||_H + b_star*|beta_a|.
    """
    residual_upper = certificate_residual_upper(delta, b_star, beta_norm)
    return evaluate_gate(
        nu=nu,
        residual_l2=(Fraction(0), residual_upper),
        enstrophy=enstrophy,
        peak_strain=peak_strain,
        bits=bits,
        pi_terms=pi_terms,
    )


def evaluate_gate(
    *,
    nu: tuple[Fraction, Fraction],
    residual_l2: tuple[Fraction, Fraction],
    enstrophy: tuple[Fraction, Fraction],
    peak_strain: tuple[Fraction, Fraction],
    bits: int = 192,
    pi_terms: int = 48,
) -> GateResult:
    """Screen a candidate using outward rational enclosures.

    nu       = [nu-, nu+]
    residual_l2 = [R-, R+] for period-normalized L2_s L2_x residual
    enstrophy  = [B-, B+] for period-averaged ||grad W||_2^2
    peak_strain = [X-, X+] for ess sup_s ||grad W(s)||_2
    """
    nlo, nhi = map(Fraction, nu)
    rlo, rhi = map(Fraction, residual_l2)
    blo, bhi = map(Fraction, enstrophy)
    xlo, xhi = map(Fraction, peak_strain)
    if not (0 < nlo <= nhi and 0 <= rlo <= rhi and 0 < blo <= bhi and 0 <= xlo <= xhi):
        raise ValueError("invalid or unordered input enclosure")

    b_lo_sqrt, _ = sqrt_bounds(blo, bits)
    _, b_hi_sqrt_for_lower = sqrt_bounds(bhi, bits)
    if b_lo_sqrt == 0:
        raise ArithmeticError("increase bits to resolve positive sqrt(enstrophy lower bound)")
    eta_lower = rlo / b_hi_sqrt_for_lower
    eta_upper = rhi / b_lo_sqrt

    if eta_upper * eta_upper >= nlo:
        return GateResult(
            "REGIME_NOT_CERTIFIED",
            eta_lower,
            eta_upper,
            None,
            None,
            "The full input box is not contained in eta^2 < nu; no positive floor is certified.",
        )

    f_lower, _ = residual_floor_bounds(nlo, eta_upper, bits)
    _, f_upper = residual_floor_bounds(nhi, eta_lower, bits)
    p_lo, p_hi = pi_bounds(pi_terms)
    threshold_lower = 16 * p_lo * p_lo * f_lower
    threshold_upper = 16 * p_hi * p_hi * f_upper

    if xhi * xhi < threshold_lower:
        status = "CERTIFIED_REJECT"
        explanation = "Even the largest peak-strain enclosure is below the smallest required floor."
    elif xlo * xlo >= threshold_upper:
        status = "NECESSARY_GATE_SATISFIED"
        explanation = "Every value in the input box satisfies this necessary strain-floor inequality."
    else:
        status = "INCONCLUSIVE"
        explanation = "The peak-strain and necessary-floor enclosures overlap; refine inputs."
    return GateResult(
        status,
        eta_lower,
        eta_upper,
        threshold_lower,
        threshold_upper,
        explanation,
    )


def fraction_pair(value: Fraction) -> tuple[int, int]:
    value = Fraction(value)
    return value.numerator, value.denominator
