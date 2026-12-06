"""Exact-rational checks for the NS-06 residual-tolerant degree bound."""
from fractions import Fraction
from math import isqrt


def as_fraction(value):
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError("use exact integer, Fraction, or rational-string inputs")
    if not isinstance(value, (int, Fraction, str)):
        raise TypeError("unsupported exact-rational input")
    return Fraction(value)


def rational_sqrt(value):
    value = as_fraction(value)
    if value < 0:
        raise ValueError("negative discriminant")
    n, d = isqrt(value.numerator), isqrt(value.denominator)
    if n * n != value.numerator or d * d != value.denominator:
        return None
    return Fraction(n, d)


def residual_radius(a, b, kappa, residual):
    a, b, kappa, residual = map(
        as_fraction, (a, b, kappa, residual)
    )
    if a <= 0 or b < 0 or kappa < 0 or residual < 0:
        raise ValueError("require a>0 and b,kappa,residual>=0")
    root = rational_sqrt(b * b * kappa * kappa + 4 * a * residual)
    if root is None:
        return None
    return (b * kappa + root) / (2 * a)


def boundary_margin(a, b, kappa, residual, radius):
    a, b, kappa, residual, radius = map(
        as_fraction, (a, b, kappa, residual, radius)
    )
    return a * radius**2 - b * kappa * radius - residual


def homotopy_margin(radius, boundary, theta):
    radius, boundary, theta = map(
        as_fraction, (radius, boundary, theta)
    )
    return (1 - theta) * radius**2 + theta * boundary


if __name__ == "__main__":
    a, b, kappa, eps = map(
        as_fraction, (1, 1, Fraction(1, 4), Fraction(3, 64))
    )
    rstar = residual_radius(a, b, kappa, eps)
    assert rstar == Fraction(3, 8)
    assert boundary_margin(a, b, kappa, eps, rstar) == 0
    r = Fraction(7, 16)
    margin = boundary_margin(a, b, kappa, eps, r)
    assert margin == Fraction(9, 256) and margin > 0
    assert boundary_margin(a, b, kappa, eps, Fraction(5, 16)) < 0
    for theta in map(as_fraction, (0, Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), 1)):
        assert homotopy_margin(r, margin, theta) > 0
    print("PASS: exact residual radius, under/over-radius margins, and homotopy positivity")
