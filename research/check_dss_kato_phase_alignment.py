"""Exact discrete phase-index checker for DSS Kato-window alignment.

The analytic Fubini identity is proved in the companion note. This module
checks the offset-window indexing and period-translation bookkeeping with
exact rational, piecewise-constant periodic data.
"""
from fractions import Fraction


def _q(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise ValueError(f"{name} must be an exact integer or Fraction")
    result = Fraction(value)
    if result < 0:
        raise ValueError(f"{name} must be nonnegative")
    return result


def _positive_int(value, name):
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value


def phase_window_mass(periodic_values, *, theta, offset, length):
    """Integrate unit-cell piecewise-constant data on [theta+offset, ...]."""
    period = len(periodic_values)
    _positive_int(period, "period")
    if isinstance(theta, bool) or not isinstance(theta, int):
        raise ValueError("theta must be an integer phase index")
    if isinstance(offset, bool) or not isinstance(offset, int) or offset < 0:
        raise ValueError("offset must be a nonnegative integer")
    length = _positive_int(length, "length")
    if length > period:
        raise ValueError("window length cannot exceed the period")
    values = [_q(value, "periodic value") for value in periodic_values]
    return sum(
        (values[(theta + offset + k) % period] for k in range(length)),
        Fraction(0),
    )


def phase_average_identity(periodic_values, *, offset, length):
    """Return both sides of sum_theta A_offset(theta) = length * period_mass."""
    period = len(periodic_values)
    _positive_int(period, "period")
    values = [_q(value, "periodic value") for value in periodic_values]
    lhs = sum(
        (
            phase_window_mass(values, theta=theta, offset=offset, length=length)
            for theta in range(period)
        ),
        Fraction(0),
    )
    rhs = length * sum(values, Fraction(0))
    if lhs != rhs:
        raise AssertionError("offset phase-average identity failed")
    return lhs, rhs


def shifted_profile_value(periodic_values, *, theta, relative_time, period_index=0):
    """Profile phase sampled at s_n+h, where s_n=nP+theta."""
    period = len(periodic_values)
    _positive_int(period, "period")
    if isinstance(theta, bool) or not isinstance(theta, int):
        raise ValueError("theta must be an integer phase index")
    if isinstance(relative_time, bool) or not isinstance(relative_time, int):
        raise ValueError("relative_time must be an integer")
    if isinstance(period_index, bool) or not isinstance(period_index, int):
        raise ValueError("period_index must be an integer")
    values = [_q(value, "periodic value") for value in periodic_values]
    return values[(period_index * period + theta + relative_time) % period]


def aligned_window_absolute(period, *, theta, offset, length, period_index):
    """Return exact integer endpoints of the n-th translated Kato window."""
    period = _positive_int(period, "period")
    length = _positive_int(length, "length")
    if length > period:
        raise ValueError("window length cannot exceed the period")
    if any(isinstance(x, bool) or not isinstance(x, int) for x in (theta, offset, period_index)):
        raise ValueError("phase, offset, and period index must be integers")
    if offset < 0:
        raise ValueError("offset must be nonnegative")
    start = period_index * period + theta + offset
    return start, start + length
