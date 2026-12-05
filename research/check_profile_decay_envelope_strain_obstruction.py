#!/usr/bin/env python3
"""Exact-rational interval checks for the DSS profile-envelope obstruction.

This checks constants and the scalar threshold bracket only. It does not
verify the Navier-Stokes profile equation or the analytic inequalities.
"""
from fractions import Fraction as F
from math import factorial, isqrt


def sqrt_interval(n: int, digits: int = 50) -> tuple[F, F]:
    """Return rational lo < sqrt(n) < hi, certified by integer squares."""
    scale = 10**digits
    q = isqrt(n * scale * scale)
    lo, hi = F(q, scale), F(q + 1, scale)
    assert lo * lo <= n < hi * hi
    return lo, hi


def atan_reciprocal_interval(q: int, terms: int) -> tuple[F, F]:
    """Alternating-series enclosure for atan(1/q)."""
    total = F(0)
    for k in range(terms):
        term = F(1, (2 * k + 1) * q ** (2 * k + 1))
        total += term if k % 2 == 0 else -term
    remainder = F(1, (2 * terms + 1) * q ** (2 * terms + 1))
    if terms % 2 == 0:
        return total, total + remainder
    return total - remainder, total


def pi_interval() -> tuple[F, F]:
    """Machin formula with alternating arctangent remainder bounds."""
    a_lo, a_hi = atan_reciprocal_interval(5, 40)
    b_lo, b_hi = atan_reciprocal_interval(239, 10)
    lo = 16 * a_lo - 4 * b_hi
    hi = 16 * a_hi - 4 * b_lo
    assert F(3) < lo < hi < F(22, 7)
    return lo, hi


def radial_beta(power: int) -> F:
    """Integral_0^infinity r^2/(1+r)^power dr = B(3,power-3)."""
    assert power >= 4
    return F(factorial(2) * factorial(power - 4), factorial(power - 1))


def threshold_sign_bounds(k: F, sqrt3, coeff, lower: bool) -> F:
    z_lo = sqrt3[0] * k - F(1, 4)
    z_hi = sqrt3[1] * k - F(1, 4)
    assert z_lo > 0
    if lower:
        # Lower lhs minus upper rhs: F(k) is bounded below.
        return coeff[0] * k * k * z_lo - (F(1, 4) + F(1, 16) / z_lo) ** 2
    # Upper lhs minus lower rhs: F(k) is bounded above.
    return coeff[1] * k * k * z_hi - (F(1, 4) + F(1, 16) / z_hi) ** 2


def main() -> None:
    # Exact radial beta integrals and the resulting A_*, B_* coefficients.
    assert radial_beta(4) == F(1, 3)
    assert radial_beta(6) == F(1, 30)
    # B_* coefficient: 4 * 4*pi * B(3,1) = 16*pi/3.
    # A_* coefficient: 12 * 4*pi * B(3,3) = 8*pi/5.
    assert 4 * 4 * radial_beta(4) == F(16, 3)
    assert 12 * 4 * radial_beta(6) == F(8, 5)
    print("PASS: exact radial integrals give B_* <= 16*pi*K^2/3 and A_* <= 8*pi*K^2/5")

    # Check the algebraic simplification of (C_Sob^3/3)*pi*sqrt(128/15).
    # Both sides below are the squared coefficients after multiplying by pi.
    lhs_squared = F(16 * 128, 9 * 9 * 3 * 15)
    rhs_squared = F(32 * 32 * 10, 135 * 135)
    assert lhs_squared == rhs_squared
    print("PASS: Sobolev prefactor simplifies to 32*sqrt(10)/(135*pi)")

    sqrt3 = sqrt_interval(3)
    sqrt10 = sqrt_interval(10)
    pi = pi_interval()
    coeff = (
        F(32) * sqrt10[0] / (135 * pi[1]),
        F(32) * sqrt10[1] / (135 * pi[0]),
    )

    k_lo = F(677121, 1_000_000)
    k_hi = F(677122, 1_000_000)
    assert 2 * k_lo * sqrt3[0] > 1  # both endpoints are in the admissible range
    assert threshold_sign_bounds(k_lo, sqrt3, coeff, lower=False) < 0
    assert threshold_sign_bounds(k_hi, sqrt3, coeff, lower=True) > 0
    print("PASS: exact rational intervals prove F(0.677121) < 0 < F(0.677122)")
    print("RESULT: the unique viscosity-one threshold lies in (0.677121, 0.677122)")
    print("SCOPE: constants and scalar root bracket only; no PDE proof or blow-up theorem")


if __name__ == "__main__":
    main()
