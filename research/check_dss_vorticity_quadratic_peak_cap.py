#!/usr/bin/env python3
"""Exact-rational checks for the DSS quadratic peak-dissipation cap.

This verifies the quadratic root algebra, rational upper enclosure of the
square root, and combination with the existing period-mean cap. It does not
verify the PDE H1 identity or certify any profile bounds.
"""
from fractions import Fraction as F
from math import isqrt


def ceil_sqrt_fraction(value: F, scale: int = 10**6) -> F:
    """Return the least k/scale known by integer arithmetic to be >= sqrt(value)."""
    if value < 0 or scale <= 0:
        raise ValueError("nonnegative radicand and positive scale required")
    target = value.numerator * scale * scale
    denominator = value.denominator
    k = isqrt(target // denominator)
    while k * k * denominator < target:
        k += 1
    return F(k, scale)


def quadratic_root_upper(strain_cap: F, scale: int = 10**6) -> F:
    """Upper-bound the positive root of x^2+(3/2-2M)x-M^2=0."""
    if strain_cap < 0:
        raise ValueError("strain cap must be nonnegative")
    a = F(3, 2) - 2 * strain_cap
    discriminant = a * a + 4 * strain_cap * strain_cap
    sqrt_upper = ceil_sqrt_fraction(discriminant, scale)
    root_upper = (-a + sqrt_upper) / 2
    polynomial = root_upper * root_upper + a * root_upper - strain_cap * strain_cap
    assert root_upper >= 0
    assert polynomial >= 0
    return root_upper


def quadratic_peak_cap(B_star: F, nu: F, strain_cap: F) -> F:
    if B_star < 0 or nu <= 0:
        raise ValueError("B_star must be nonnegative and viscosity positive")
    return (B_star / nu) * quadratic_root_upper(strain_cap)


# Exact root checks, including the perfect-square case M=3/4.
for M in (F(0), F(1, 4), F(3, 4), F(1), F(3, 2), F(2)):
    a = F(3, 2) - 2 * M
    root = quadratic_root_upper(M)
    assert root * root + a * root - M * M >= 0
    if M > 0:
        below = root - F(1, 10**6)
        assert below >= 0
        assert below * below + a * below - M * M <= 0
    for j in range(0, 2001):
        x = F(j, 1000)
        if x * x + a * x - M * M <= 0:
            assert x <= root

assert quadratic_root_upper(F(3, 4)) == F(3, 4)

# Dimensional rescaling: D_quad = (B_star/nu) * x_plus.
B_star, nu, M = F(5, 4), F(3, 2), F(3, 4)
D_quad = quadratic_peak_cap(B_star, nu, M)
assert D_quad == F(5, 8)

# Compare with the alpha=0 period-mean cap. The two bounds can each win.
alpha = max(2 * M - F(3, 2), F(0))
beta = M * M * B_star / nu
assert alpha == 0
period = F(2)

mean_low = F(1, 10)
D_period_low = mean_low + beta * period / 2
assert D_period_low < D_quad
assert min(D_period_low, D_quad) == D_period_low

mean_high = F(1)
D_period_high = mean_high + beta * period / 2
assert D_quad < D_period_high
assert min(D_period_high, D_quad) == D_quad

# For 0 <= D <= D_cap, square the L^(3/2) pointwise bound exactly:
# D^(3/2) <= sqrt(D_cap) D  <=>  D^3 <= D_cap D^2.
for D in (F(0), F(1, 8), F(1, 4), F(1, 2), D_quad):
    assert D**3 <= D_quad * D**2

print("PASS: exact rational upper enclosure of the quadratic root")
print("PASS: D_quad = (B_star/nu) times the positive root")
print("PASS: period-mean and quadratic caps are combined by taking the minimum")
print("PASS: temporal L^(3/2) consequence with the combined cap")
print("SCOPE: algebraic regression only; no PDE proof or certificate verification")
