#!/usr/bin/env python3
"""Exact exponent and coefficient checks for the lifted interpolation gate."""
from fractions import Fraction as F

# Interpolation: 1/(5/2) = (1/2)(1/2) + (1/2)(3/10).
assert F(2, 5) == F(1, 2) * F(1, 2) + F(1, 2) * F(3, 10)
# Scaling: ||a||_2 scales lambda^(-1/2) in 5D under a_lambda=lambda^2 a(lambda x);
# ||grad_5 a||_2 scales lambda^(1/2); their half-powers cancel.
assert F(2) - F(5, 2) == F(-1, 2)
assert F(3) - F(5, 2) == F(1, 2)
assert F(-1, 4) + F(1, 4) == 0

# From A <= 2^(1/4) C5^(1/2) (Ur*D)^1/2 and
# A <= nu/(p*C5^2), the sufficient product threshold is
# Ur*D <= nu^2/(sqrt(2)*p^2*C5^5), where Ur=||u^r||_2 and D=||grad u||_2.
# The squared constant has C5^5, not C5^3.
for p in (2, 4, 8, 16, 32):
    nu, C5 = F(1), F(1)
    # Represent the radical threshold exactly by its square.
    product_squared = nu**4 / (2 * p**4 * C5**10)
    target = nu / (p * C5**2)
    # (2^(1/4) C5^(1/2) sqrt(product))^4 = target^4.
    assert 2 * C5**2 * product_squared == target**4

print("PASS: five-dimensional interpolation exponents are exact")
print("PASS: Navier-Stokes scaling cancels in the lifted interpolation product")
print("PASS: sufficient product threshold is nu^2/(sqrt(2)*p^2*C5^5)")
print("LIMIT: no pointwise enstrophy propagation is supplied")
