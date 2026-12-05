#!/usr/bin/env python3
"""Exact-rational interval enclosure and certified root bracket for alpha(c,Q)."""
from fractions import Fraction
from math import isqrt


def sqrt_fraction_bounds(x: Fraction, bits: int) -> tuple[Fraction, Fraction]:
    if x < 0:
        raise ValueError("square-root argument must be nonnegative")
    if bits < 1:
        raise ValueError("bits must be positive")
    scale = 1 << bits
    scaled_num = x.numerator * scale * scale
    k = isqrt(scaled_num // x.denominator)
    lo = Fraction(k, scale)
    if k * k * x.denominator == scaled_num:
        return lo, lo
    return lo, Fraction(k + 1, scale)


def alpha_interval(c: Fraction, q: Fraction, bits: int = 256
                   ) -> tuple[Fraction, Fraction]:
    if c <= 0:
        raise ValueError("c must be positive")
    cutoff = Fraction(3, 2) * c * c
    if q <= cutoff:
        return Fraction(0), Fraction(0)

    d_lo, d_hi = sqrt_fraction_bounds(9 * c * c + 48 * q, bits)
    gap = 2 * q - 3 * c * c
    factor = 2 * gap ** 3 / (q * q)

    # For D>0, (D+3c)/(D+9c)^3 is strictly decreasing in D.
    def value(d: Fraction) -> Fraction:
        return factor * (d + 3 * c) / (d + 9 * c) ** 3

    return value(d_hi), value(d_lo)


def alpha_equals_rational(c: Fraction, q: Fraction,
                          rho: Fraction) -> bool:
    """Decide alpha(c,q) == rho exactly for rational c,q,rho.

    With D^2 = 9c^2 + 48q, clear denominators in
      2(2q-3c^2)^3 (D+3c) = rho*q^2 (D+9c)^3.
    Reducing D^3 and D^2 leaves A*D+B=0 with rational A,B.
    Since D>0, this is equivalent to A=B=0, or A*B<0 and
    B^2=A^2*(9c^2+48q).
    """
    if c <= 0 or rho <= 0:
        return False
    if q <= Fraction(3, 2) * c * c:
        return False

    gap = 2 * q - 3 * c * c
    n = 2 * gap ** 3
    m = rho * q * q
    a = n - m * (252 * c * c + 48 * q)
    b = 3 * n * c - m * (972 * c ** 3 + 1296 * c * q)
    radicand = 9 * c * c + 48 * q

    if a == 0:
        return b == 0
    return a * b < 0 and b * b == a * a * radicand


def refine_bracket(c: Fraction, rho: Fraction, lo: Fraction, hi: Fraction,
                   tolerance: Fraction = Fraction(1, 10**24),
                   bits: int = 256
                   ) -> tuple[Fraction, Fraction]:
    """Refine a valid strict bracket; return a point if a rational root is hit."""
    if lo >= hi or tolerance <= 0 or bits < 1:
        raise ValueError("invalid bracket, tolerance, or precision")
    if alpha_equals_rational(c, lo, rho):
        return lo, lo
    if alpha_equals_rational(c, hi, rho):
        return hi, hi
    if alpha_interval(c, lo, bits)[1] >= rho:
        raise ValueError("lower endpoint is not certified below rho")
    if alpha_interval(c, hi, bits)[0] <= rho:
        raise ValueError("upper endpoint is not certified above rho")

    for _ in range(512):
        if hi - lo <= tolerance:
            return lo, hi
        mid = (lo + hi) / 2
        if alpha_equals_rational(c, mid, rho):
            return mid, mid

        separated = False
        current_bits = bits
        for _ in range(5):
            a_lo, a_hi = alpha_interval(c, mid, current_bits)
            if a_hi < rho:
                lo = mid
                separated = True
                break
            if a_lo > rho:
                hi = mid
                separated = True
                break
            current_bits *= 2
        if not separated:
            raise ArithmeticError(
                "could not separate midpoint from rho; increase initial bits"
            )

    if hi - lo > tolerance:
        raise ArithmeticError("bisection limit reached before requested width")
    return lo, hi


def certified_root_bracket(c: Fraction, rho: Fraction,
                           tolerance: Fraction = Fraction(1, 10**24),
                           bits: int = 256
                           ) -> tuple[Fraction, Fraction] | None:
    """Bracket the unique root alpha(c,Q)=rho using exact rational bounds.

    Returns None when rho>=1/3, because alpha(c,Q)<1/3 for every finite Q.
    Raises rather than returning a bracket wider than tolerance if the
    requested precision is insufficient.
    """
    if c <= 0 or rho <= 0 or tolerance <= 0 or bits < 1:
        raise ValueError("c, rho, tolerance and bits must be positive")
    if rho >= Fraction(1, 3):
        return None

    lo = Fraction(3, 2) * c * c
    hi = max(3 * c * c, Fraction(1))
    while True:
        if alpha_equals_rational(c, hi, rho):
            return hi, hi
        if alpha_interval(c, hi, bits)[0] > rho:
            break
        hi *= 2

    return refine_bracket(c, rho, lo, hi, tolerance, bits)


def main() -> None:
    c = Fraction(1, 4)
    assert certified_root_bracket(c, Fraction(1, 3)) is None
    assert certified_root_bracket(c, Fraction(2, 5)) is None

    for rho in (Fraction(1, 1000), Fraction(1, 100),
                Fraction(1, 10), Fraction(1, 5), Fraction(3, 10)):
        lo, hi = certified_root_bracket(c, rho)
        assert lo <= hi
        assert hi - lo <= Fraction(1, 10**24)
        if lo == hi:
            assert alpha_equals_rational(c, lo, rho)
        else:
            assert alpha_interval(c, lo)[1] < rho
            assert alpha_interval(c, hi)[0] > rho

    # Exact rational root: c=1, Q=9/2 gives D=15 and alpha=1/36.
    # This is the midpoint of [3,6]. The old loop exhausted five precision
    # attempts and returned the unchanged width-3 bracket.
    exact_c = Fraction(1)
    exact_q = Fraction(9, 2)
    exact_rho = Fraction(1, 36)
    assert alpha_interval(exact_c, exact_q) == (exact_rho, exact_rho)
    assert alpha_equals_rational(exact_c, exact_q, exact_rho)
    assert not alpha_equals_rational(exact_c, exact_q, Fraction(1, 35))

    # Reproduce the old failure: five refinements cannot separate an exact
    # midpoint root, so the old code leaves the width-3 bracket unchanged.
    midpoint = (Fraction(3) + Fraction(6)) / 2
    a_lo, a_hi = alpha_interval(exact_c, midpoint)
    assert a_lo == exact_rho == a_hi
    legacy_lo, legacy_hi = Fraction(3), Fraction(6)
    for _ in range(5):
        if a_hi < exact_rho:
            legacy_lo = midpoint
            break
        if a_lo > exact_rho:
            legacy_hi = midpoint
            break
    assert (legacy_lo, legacy_hi) == (Fraction(3), Fraction(6))

    assert refine_bracket(
        exact_c, exact_rho, Fraction(3), Fraction(6)
    ) == (exact_q, exact_q)
    exact_bracket = certified_root_bracket(exact_c, exact_rho)
    assert exact_bracket is not None
    assert exact_bracket[0] <= exact_q <= exact_bracket[1]
    assert exact_bracket[1] - exact_bracket[0] <= Fraction(1, 10**24)

    print("PASS: exact rational square-root enclosures and outward alpha bounds")
    print("PASS: certified monotone brackets meet the requested width")
    print("PASS: reproduced old width-3 midpoint failure")
    print("PASS: exact algebraic equality returns the midpoint root")
    print("PASS: rho>=1/3 branch and non-equality checks")

if __name__ == "__main__":
    main()
