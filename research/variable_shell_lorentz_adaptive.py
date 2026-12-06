#!/usr/bin/env python3
"""Exact rational Lorentz shell bounds with strict near-one cube-root gaps."""
from fractions import Fraction


def ceil_cuberoot(n: int) -> int:
    """Smallest integer m with m**3 >= n."""
    if type(n) is not int or n < 0:
        raise ValueError("n must be a nonnegative integer")
    lo, hi = 0, max(1, n)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**3 >= n:
            hi = mid
        else:
            lo = mid + 1
    return lo


def rational_cuberoot_upper(x: Fraction, denominator: int = 10**6) -> Fraction:
    """Return r >= cube_root(x), with r < 1 whenever 0 <= x < 1.

    Since 1-cuberoot(x) >= (1-x)/3, choosing D > 3/(1-x)
    makes the upward rational rounding error (at most 1/D) strictly
    smaller than the distance from cube_root(x) to one.
    """
    if not isinstance(x, Fraction) or not 0 <= x <= 1:
        raise ValueError("x must be a Fraction in [0, 1]")
    if type(denominator) is not int or denominator < 1:
        raise ValueError("denominator must be a positive integer")
    if x == 1:
        return Fraction(1)
    adaptive = (3 * x.denominator) // (x.denominator - x.numerator) + 1
    d = max(denominator, adaptive)
    scaled_ceiling = (x.numerator * d**3 + x.denominator - 1) // x.denominator
    result = Fraction(ceil_cuberoot(scaled_ceiling), d)
    if result**3 < x or result >= 1:
        raise ArithmeticError("failed to construct a strict rational cube-root enclosure")
    return result


def one_minus_rho_power_lower(rho: Fraction, q: int) -> Fraction:
    if not isinstance(rho, Fraction) or not 0 < rho < 1:
        raise ValueError("rho must be a Fraction in (0, 1)")
    if type(q) is not int or q < 1:
        raise ValueError("q must be a positive integer")
    if q >= 3:
        return 1 - rho
    return 1 - rational_cuberoot_upper(rho**q)


def per_shell_integral_lower(c: Fraction, rho: Fraction, q: int) -> Fraction:
    if not isinstance(c, Fraction) or c <= 0:
        raise ValueError("c must be a positive Fraction")
    gap = one_minus_rho_power_lower(rho, q)
    if gap <= 0:
        raise ArithmeticError("strictly positive shell gap was lost")
    return Fraction(3, q) * c**q * gap


def cumulative_qth_power_lower(c: Fraction, rho: Fraction, q: int,
                               shells: int) -> Fraction:
    if type(shells) is not int or shells < 1:
        raise ValueError("shells must be a positive integer")
    return shells * per_shell_integral_lower(c, rho, q)
