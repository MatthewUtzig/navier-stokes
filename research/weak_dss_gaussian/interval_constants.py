"""Exact rational enclosures for constants in DSS twisted frequencies.

This module produces rigorous rational intervals for pi using Machin's
identity and the alternating arctangent series. It can propagate those
intervals through omega=(2*pi*j-ell*alpha)/period when alpha and period are
provided as certified rational intervals. It does not certify externally
supplied alpha/period data or the Navier-Stokes profile itself.
"""
from fractions import Fraction


def _as_fraction(value):
    return value if isinstance(value, Fraction) else Fraction(value)


def interval_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def interval_neg(a):
    return -a[1], -a[0]


def interval_sub(a, b):
    return interval_add(a, interval_neg(b))


def interval_scale(a, scalar):
    scalar = _as_fraction(scalar)
    if scalar >= 0:
        return scalar * a[0], scalar * a[1]
    return scalar * a[1], scalar * a[0]


def interval_mul(a, b):
    products = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return min(products), max(products)


def interval_div_positive(a, denominator):
    """Divide an interval by a strictly positive interval."""
    lo, hi = map(_as_fraction, denominator)
    if lo <= 0 or hi < lo:
        raise ValueError("denominator interval must be ordered and strictly positive")
    return interval_mul(a, (1 / hi, 1 / lo))


def arctan_reciprocal_bounds(q, terms=16):
    """Enclose atan(1/q), q>=1, by adjacent alternating partial sums."""
    q = int(q)
    terms = int(terms)
    if q < 1:
        raise ValueError("q must be at least one")
    if terms < 1:
        raise ValueError("terms must be positive")
    x = Fraction(1, q)

    def partial(count):
        total = Fraction(0)
        for k in range(count):
            term = x ** (2 * k + 1) / (2 * k + 1)
            total += term if k % 2 == 0 else -term
        return total

    left, right = partial(terms), partial(terms + 1)
    return min(left, right), max(left, right)


def pi_bounds(terms=16):
    """Rigorous rational enclosure from pi=16 atan(1/5)-4 atan(1/239)."""
    a_lo, a_hi = arctan_reciprocal_bounds(5, terms)
    b_lo, b_hi = arctan_reciprocal_bounds(239, terms)
    return 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo


def twisted_frequency_bounds(ell, j, alpha_bounds, period_bounds, pi_term_count=16):
    """Enclose (2*pi*j-ell*alpha)/period using exact rational arithmetic.

    alpha_bounds and period_bounds are ordered Fraction-compatible pairs;
    period_bounds must be strictly positive. No floating-point arithmetic is
    used in constructing the returned endpoints.
    """
    alpha = tuple(map(_as_fraction, alpha_bounds))
    period = tuple(map(_as_fraction, period_bounds))
    if len(alpha) != 2 or alpha[0] > alpha[1]:
        raise ValueError("alpha interval must be ordered")
    if len(period) != 2 or period[0] <= 0 or period[0] > period[1]:
        raise ValueError("period interval must be ordered and strictly positive")
    pi_interval = pi_bounds(pi_term_count)
    numerator = interval_sub(
        interval_scale(pi_interval, 2 * int(j)),
        interval_scale(alpha, int(ell)),
    )
    return interval_div_positive(numerator, period)
