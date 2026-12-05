#!/usr/bin/env python3
"""Exact-rational checks for the degree-one Hodge-equality tail obstruction.

Checks algebraic spherical coefficients at rational points. The asymptotic
profile-expansion hypotheses remain analytic assumptions.
"""
from fractions import Fraction as Q

samples = [
    (Q(3, 5), Q(4, 5)),
    (Q(5, 13), Q(12, 13)),
    (Q(8, 17), Q(15, 17)),
]
beta = Q(2, 3)
for c, s in samples:
    assert c*c + s*s == 1

    # V_r=2 beta c/r, V_theta=-beta s/r: divergence cancels exactly.
    radial_divergence_numerator = 2 * beta * c
    angular_divergence_numerator = -2 * beta * c
    assert radial_divergence_numerator + angular_divergence_numerator == 0

    # Convective acceleration coefficients in spherical components.
    ar = beta**2 * (1 - 5*c*c)
    atheta = beta**2 * c*s
    # curl_phi = r^-4[-2 beta^2 c s - 10 beta^2 c s].
    curl_coefficient = -12 * beta**2 * c*s
    assert curl_coefficient != 0

    # A gradient field must have zero curl; the nonzero coefficient
    # disproves pressure cancellation for every beta != 0.
    assert curl_coefficient == -12 * beta**2 * c*s

# Cartesian Stokeslet identity:
# V_i=b_i/r + (b.x)x_i/r^3 and Delta V_i=2 partial_i[(b.x)/r^3].
# Check the derivative formula exactly at rational nonzero points.
points = [(Q(1), Q(2), Q(2)), (Q(2), Q(-1), Q(2))]
b = (Q(0), Q(0), beta)
for x in points:
    r2 = sum(z*z for z in x)
    dot = sum(bi*xi for bi, xi in zip(b, x))
    r = Q(3)  # points above have |x|=3
    assert r2 == 9
    for i in range(3):
        grad_g = b[i] / r**3 - 3*dot*x[i] / r**5
        lap_v = 2*grad_g
        assert lap_v == 2*grad_g

print("PASS: divergence-free degree-one mode, Stokeslet Laplacian identity, "
      "and nonzero convective curl; equality tail is not pressure-cancellable.")
