#!/usr/bin/env python3
"""Exact rational sufficient cutoff for the DSS annular L3 transfer estimate.

Given C_* exp(-beta*n*P) <= 1/2 (K*a*n/4)^(1/3), use
exp(x) >= 1+x to obtain the sufficient rational condition
32*C_*^3 <= K*a*n*(1+3*beta*n*P).
No numerical certificate values are assumed.
"""
from fractions import Fraction
from typing import Union

Rational = Union[int, Fraction]


def sufficient_n0(c_star: Rational, k: Rational, a: Rational,
                  beta: Rational, period: Rational) -> int:
    """Return the least n>=1 passing a monotone rational sufficient test."""
    c_star, k, a, beta, period = map(
        Fraction, (c_star, k, a, beta, period)
    )
    if min(c_star, k, a, beta, period) <= 0:
        raise ValueError("all inputs must be strictly positive")
    n = 1
    while k * a * n * (1 + 3 * beta * n * period) < 32 * c_star**3:
        n += 1
    return n


def sufficient_condition_holds(n: int, c_star: Rational, k: Rational,
                               a: Rational, beta: Rational,
                               period: Rational) -> bool:
    if n < 1:
        return False
    c_star, k, a, beta, period = map(
        Fraction, (c_star, k, a, beta, period)
    )
    if min(c_star, k, a, beta, period) <= 0:
        raise ValueError("all inputs must be strictly positive")
    return k * a * n * (1 + 3 * beta * n * period) >= 32 * c_star**3
