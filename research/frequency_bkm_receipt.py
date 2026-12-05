"""Conditional physical BKM receipts from Dirichlet-quotient data.

Inputs must be independently verified enclosures on one unforced classical
trajectory. This arithmetic helper neither certifies those inputs nor solves
the Navier–Stokes equations.
"""
import re
from fractions import Fraction

_RATIONAL = re.compile(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", re.ASCII)
_SCALE = 1 << 40
_TERMS = 16
_SQRT3_LO = Fraction(265, 153)


def _q(v):
    if type(v) is int:
        if v.bit_length() > 400:
            raise ValueError("oversized integer")
        return Fraction(v)
    if type(v) is not str or len(v) > 128 or not _RATIONAL.fullmatch(v):
        raise ValueError("expected exact bounded rational")
    return Fraction(v)


def _floor(v):
    return Fraction((v.numerator * _SCALE) // v.denominator, _SCALE)


def _ceil(v):
    return -_floor(-v)


def _small_log(y):
    """Exact enclosure for 1 <= y <= 2 using the atanh series."""
    if not 1 <= y <= 2:
        raise ValueError("invalid reduced logarithm")
    z = (y - 1) / (y + 1)
    square = z*z
    term = z
    partial = Fraction(0)
    for k in range(_TERMS):
        partial += 2*term / (2*k + 1)
        term *= square
    tail = 2*term / ((2*_TERMS + 1)*(1-square))
    return partial, partial + tail


def _ln_bounds(r):
    if r <= 0:
        raise ValueError("logarithm needs positive argument")
    k = r.numerator.bit_length() - r.denominator.bit_length()
    power = Fraction(1 << k) if k >= 0 else Fraction(1, 1 << -k)
    y = r / power
    if y < 1:
        k -= 1
        y *= 2
    lo, hi = _small_log(y)
    l2, h2 = _small_log(Fraction(2))
    if k >= 0:
        lo, hi = lo + k*l2, hi + k*h2
    else:
        lo, hi = lo + k*h2, hi + k*l2
    return _floor(lo), _ceil(hi)


def log_bounds(ratio):
    """Return outward dyadic-rounded exact rational logarithm bounds."""
    return tuple(str(x) for x in _ln_bounds(_q(ratio)))


def separated_spectrum_debt(duration, alpha, beta, low_lambda, high_lambda, q_upper):
    """Lower bound on integral(P/Z-Z/E) with two certified spectral bands.

    alpha and beta are lower bounds on fractions of kinetic energy in
    lambda<=low_lambda and lambda>=high_lambda; q_upper bounds Z/E from
    above throughout the interval. lambda is the eigenvalue of -Delta.
    """
    dt, a, b, low, high, q = map(_q, (duration, alpha, beta, low_lambda,
                                       high_lambda, q_upper))
    if not (dt > 0 and a >= 0 and b >= 0 and a+b <= 1 and
            0 <= low < high and q > 0):
        raise ValueError("invalid spectral or interval enclosure")
    value = Fraction(0) if a+b == 0 else dt*a*b*(high-low)**2/((a+b)*q)
    if len(str(value)) > 128:
        value = _floor(value)
    if len(str(value)) > 128:
        raise ValueError("spectral bound exceeds receipt size")
    return str(value)


def frequency_bkm_lower(q_start_upper, q_end_lower, viscosity, debt_lower):
    """Lower BKM mass on one physical interval; return exact rational string.

    q=Z/E is positive at both endpoints. debt_lower bounds the integral
    of P/Z-Z/E from below and must be nonnegative. The endpoint enclosures,
    viscosity, and debt must belong to the same actual trajectory.
    """
    qa, qb, nu, debt = map(_q, (q_start_upper, q_end_lower, viscosity, debt_lower))
    if not (qa > 0 and qb > 0 and nu > 0 and debt >= 0):
        raise ValueError("invalid frequency enclosure")
    lo, _ = _ln_bounds(qb/qa)
    bracket = lo/2 + nu*debt
    if bracket <= 0:
        return "0"
    mass = _floor(_SQRT3_LO*bracket)
    if len(str(mass)) > 128:
        raise ValueError("BKM bound exceeds receipt size")
    return str(mass)
