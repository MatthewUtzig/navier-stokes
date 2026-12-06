"""Exact-rational scaling facts for one-derivative heat Duhamel maps.

This module checks exponent arithmetic only. It does not estimate a Navier–Stokes
solution or establish a PDE regularity/blow-up statement.
"""
from fractions import Fraction
from typing import Union

Rational = Union[int, Fraction]


def heat_derivative_exponent(d: int, p: Rational, q: Rational) -> Fraction:
    """Return gamma = 1/2 + d/2 (1/p - 1/q) exactly."""
    if type(d) is not int or d <= 0:
        raise ValueError("dimension must be a positive integer")
    p, q = Fraction(p), Fraction(q)
    if p <= 0 or q <= 0 or p > q:
        raise ValueError("require 0 < p <= q")
    return Fraction(1, 2) + Fraction(d, 2) * (1 / p - 1 / q)


def absolute_time_integrable(gamma: Rational) -> bool:
    """Whether tau**(-gamma) is locally integrable at tau=0."""
    return Fraction(gamma) < 1


def endpoint_shell_mass(gamma: Rational) -> str:
    """Classify dyadic-shell contributions near zero."""
    gamma = Fraction(gamma)
    if gamma < 1:
        return "summable"
    if gamma == 1:
        return "constant"
    return "growing"
