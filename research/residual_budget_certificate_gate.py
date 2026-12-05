"""Certificate-facing rational gate for the period-averaged residual floor.

Inputs are outward enclosures: nu_lower > 0, B_lower > 0, R2_upper >= 0.
All calculations are exact Fraction arithmetic except no numerical roots are
used: roots are enclosed by rational dyadic bounds.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


@dataclass(frozen=True)
class ResidualGate:
    rho_upper: F
    positive_floor_certified: bool
    peak_strain_lower: F | None
    q_upper: F | None


def sqrt_lower(x: F, bits: int) -> F:
    if x < 0 or bits <= 0:
        raise ValueError("sqrt enclosure requires x >= 0 and bits > 0")
    scale = 1 << bits
    integer = (x.numerator * scale * scale) // x.denominator
    return F(isqrt(integer), scale)


def sqrt_upper(x: F, bits: int) -> F:
    lower = sqrt_lower(x, bits)
    if lower * lower == x:
        return lower
    return lower + F(1, 1 << bits)


def fourth_root_lower(x: F, bits: int) -> F:
    if x < 0 or bits <= 0:
        raise ValueError("fourth-root enclosure requires x >= 0 and bits > 0")
    scale = 1 << bits
    integer = (x.numerator * scale**4) // x.denominator
    return F(isqrt(isqrt(integer)), scale)


def _exact_fraction(value: F | int, name: str) -> F:
    # Float-to-Fraction conversion preserves a binary approximation, not an
    # independently certified outward endpoint. Reject it at this boundary.
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise TypeError(f"{name} must be an exact int or Fraction")
    return F(value)


def certify_residual_floor(
    nu_lower: F,
    residual_l2_upper: F,
    strain_rms_sq_lower: F,
    *,
    bits: int = 128,
) -> ResidualGate:
    """Certify rho=R2^2/(nu*B)<1 and a conservative peak-strain floor.

    The theorem's positive-floor condition eta^2 < nu is equivalent to
    R2^2 < nu*B. For the lower bound, use monotonicity of the optimized
    expression in nu and eta, and outward dyadic root enclosures.
    """
    nu_lower = _exact_fraction(nu_lower, "nu_lower")
    residual_l2_upper = _exact_fraction(residual_l2_upper, "residual_l2_upper")
    strain_rms_sq_lower = _exact_fraction(strain_rms_sq_lower, "strain_rms_sq_lower")
    if nu_lower <= 0 or strain_rms_sq_lower <= 0 or residual_l2_upper < 0:
        raise ValueError("require nu_lower>0, B_lower>0, R2_upper>=0")
    if type(bits) is not int or bits < 16:
        raise ValueError("bits must be an integer of at least 16")

    rho = residual_l2_upper**2 / (nu_lower * strain_rms_sq_lower)
    if rho >= 1:
        return ResidualGate(rho, False, None, None)

    # q = eta/sqrt(nu) = sqrt(rho). Round q upward.
    # Refine until the upward q bound and downward a bound preserve the
    # strict positive margin. Since rho<1, this terminates for rational rho.
    while True:
        q_hi = sqrt_upper(rho, bits)
        if q_hi < 1:
            a_lo = sqrt_lower(q_hi**2 + 3, bits) - q_hi
            if a_lo > q_hi:
                break
        bits *= 2

    # h(q)=(a(q)-q)/sqrt(a(q)) decreases in q and increases in a.
    # Therefore this is a rational lower bound for h(sqrt(rho)).
    h_lower = (a_lo - q_hi) / sqrt_upper(a_lo, bits)

    # nu^(3/4) lower bound; pi>3 and sqrt(3)>1732/1000.
    nu_three_quarters_lower = fourth_root_lower(nu_lower**3, bits)
    coefficient_lower = F(12 * 1732, 1000)
    peak_lower = coefficient_lower * nu_three_quarters_lower * h_lower
    if peak_lower <= 0:
        raise ArithmeticError("positive residual regime produced no positive floor")
    return ResidualGate(rho, True, peak_lower, q_hi)


def excludes_candidate(gate: ResidualGate, peak_strain_upper: F | int) -> bool:
    """Return True only when a certified peak upper bound is below the floor."""
    peak_upper = _exact_fraction(peak_strain_upper, "peak_strain_upper")
    if peak_upper < 0:
        raise ValueError("peak_strain_upper must be nonnegative")
    return (
        gate.positive_floor_certified
        and gate.peak_strain_lower is not None
        and peak_upper < gate.peak_strain_lower
    )


def main() -> None:
    good = certify_residual_floor(F(5, 4), F(1, 2), F(1))
    assert good.rho_upper == F(1, 5)
    assert good.positive_floor_certified
    assert good.peak_strain_lower is not None and good.peak_strain_lower > 0
    assert good.q_upper is not None and good.q_upper < 1

    # Exclusion is strict: an upper bound below the certified lower floor
    # rules out the candidate; equality or overlap does not.
    assert good.peak_strain_lower is not None
    assert excludes_candidate(good, good.peak_strain_lower / 2)
    # A profile-bounds pipeline upper bound for X_* below the residual floor
    # is a genuine incompatibility certificate (sample value only).
    assert excludes_candidate(good, F(1))
    assert not excludes_candidate(good, good.peak_strain_lower)
    assert not excludes_candidate(good, good.peak_strain_lower + 1)
    assert not excludes_candidate(certify_residual_floor(F(1), F(1), F(1)), F(0))

    # Approximate floating inputs and booleans are rejected: callers must
    # supply exact rational outward endpoints from a validated certificate.
    for invalid_args in (
        (1.0, F(0), F(1)),
        (F(1), 0.1, F(1)),
        (F(1), F(0), True),
        (True, F(0), F(1)),
    ):
        try:
            certify_residual_floor(*invalid_args)
        except TypeError:
            pass
        else:
            raise AssertionError("inexact or boolean enclosure input accepted")
    try:
        certify_residual_floor(F(1), F(0), F(1), bits=True)
    except ValueError:
        pass
    else:
        raise AssertionError("boolean precision accepted")

    for invalid_peak in (0.1, True, F(-1)):
        try:
            excludes_candidate(good, invalid_peak)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError("invalid peak-strain enclosure accepted")

    # Boundary and supercritical residual budgets cannot certify a positive floor.
    edge = certify_residual_floor(F(1), F(1), F(1))
    over = certify_residual_floor(F(1), F(3, 2), F(1))
    assert edge.rho_upper == 1 and not edge.positive_floor_certified
    assert over.rho_upper > 1 and not over.positive_floor_certified
    assert edge.peak_strain_lower is None and over.peak_strain_lower is None

    # Check the dyadic lower bound against direct floating evaluation for
    # representative rational inputs; this is a regression, not certification.
    import math
    for nu, r2, B in (
        (F(1), F(0), F(1)),
        (F(5, 4), F(1, 2), F(1)),
        (F(7, 3), F(1, 3), F(2)),
        (F(3), F(1), F(2)),
    ):
        result = certify_residual_floor(nu, r2, B)
        if not result.positive_floor_certified:
            continue
        rho = float(result.rho_upper)
        q = math.sqrt(rho)
        a = math.sqrt(q*q + 3.0) - q
        exact_formula = 4.0 * math.sqrt(3.0) * math.pi * float(nu)**0.75 * (a-q)/math.sqrt(a)
        assert float(result.peak_strain_lower) <= exact_formula

    print("PASS: exact rational residual ratio R2^2/(nu*B)")
    print("PASS: strict positive-floor gate rho<1")
    print("PASS: outward dyadic root bounds produce positive conservative floors")
    print("NOTE: this screens supplied enclosures; it does not certify a profile or PDE.")


if __name__ == "__main__":
    main()
