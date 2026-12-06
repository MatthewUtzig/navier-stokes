#!/usr/bin/env python3
"""Exact-rational regression for general derivative heat-Duhamel scaling."""
from fractions import Fraction


def gamma(dimension, p, q, derivative_order=1):
    return Fraction(derivative_order, 2) + Fraction(dimension, 2) * (
        Fraction(1, 1) / p - Fraction(1, 1) / q
    )


def concentration_exponent(dimension, p, q, derivative_order=1):
    return 2 - derivative_order - dimension * (
        Fraction(1, 1) / p - Fraction(1, 1) / q
    )


def young_time_integrable(dimension, p, q, derivative_order=1):
    return gamma(dimension, p, q, derivative_order) < 1


# Five-dimensional eta source: L^(5/3,1) -> L^(5,1), one derivative.
p, q = Fraction(5, 3), Fraction(5, 1)
assert gamma(5, p, q) == Fraction(3, 2)
assert concentration_exponent(5, p, q) == -1
assert not young_time_integrable(5, p, q)

# Subcritical target q=12/5: integrable kernel and the expected T^(1/24).
assert gamma(5, p, Fraction(12, 5)) == Fraction(23, 24)
assert concentration_exponent(5, p, Fraction(12, 5)) == Fraction(1, 12)
assert young_time_integrable(5, p, Fraction(12, 5))

# Three-dimensional first derivative: the p=3/2 -> q=3 line is endpoint.
assert gamma(3, Fraction(3, 2), Fraction(3, 1)) == 1
assert not young_time_integrable(3, Fraction(3, 2), Fraction(3, 1))
assert gamma(3, Fraction(3, 2), Fraction(5, 2)) == Fraction(9, 10)
assert young_time_integrable(3, Fraction(3, 2), Fraction(5, 2))

# Two derivatives: for p <= q the time kernel is never integrable.
assert gamma(5, Fraction(2, 1), Fraction(3, 1), derivative_order=2) > 1
assert not young_time_integrable(5, Fraction(2, 1), Fraction(3, 1), derivative_order=2)

# Verify the identity exponent = 2(1-gamma) across representative cases.
cases = [
    (5, Fraction(5, 3), Fraction(5, 1), 1),
    (5, Fraction(5, 3), Fraction(12, 5), 1),
    (3, Fraction(3, 2), Fraction(5, 2), 1),
    (7, Fraction(2, 1), Fraction(7, 3), 2),
]
for d, pin, pout, m in cases:
    assert concentration_exponent(d, pin, pout, m) == 2 * (
        1 - gamma(d, pin, pout, m)
    )

print({
    "eta_gamma": str(gamma(5, p, q)),
    "eta_concentration_exponent": str(concentration_exponent(5, p, q)),
    "subcritical_gamma": str(gamma(5, p, Fraction(12, 5))),
    "3d_endpoint_gamma": str(gamma(3, Fraction(3, 2), Fraction(3, 1))),
    "general_scaling_identity": "passed",
})
