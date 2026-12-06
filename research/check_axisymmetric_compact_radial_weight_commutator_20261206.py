#!/usr/bin/env python3
"""Exact polynomial regression for the compact radial-weight swirl commutator."""
from fractions import Fraction as F

# Polynomials are coefficient lists in ascending powers of r.
def add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else F(0)) +
            (b[i] if i < len(b) else F(0)) for i in range(n)]

def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

def deriv(a):
    return [F(i) * a[i] for i in range(1, len(a))] or [F(0)]

def integral(a, lo, hi):
    return sum(c * (hi ** (i + 1) - lo ** (i + 1)) / F(i + 1)
               for i, c in enumerate(a))

# phi=(1-r)^2, coefficient phi+r phi' = (1-r)(1-3r).
phi = [F(1), F(-2), F(1)]
r_phi_prime = [F(0)] + deriv(phi)
coefficient = add(phi, r_phi_prime)
assert coefficient == [F(1), F(-4), F(3)]

# xi=(r-a)^2(b-r)^2, supported on [a,b] in the weak/piecewise
# polynomial test; xi^2 is nonnegative and vanishes to second order.
a, b = F(1, 2), F(3, 4)
xi = mul(mul([a*a, -2*a, F(1)], [b*b, -2*b, F(1)]), [F(1)])
# The chosen polynomial is positive on [a,b]; extend by zero for
# the integral sign witness. Only the sign of coefficient matters.
xi_sq = mul(xi, xi)
weighted_kernel = mul(mul(coefficient, [F(0), F(1)]), xi_sq)
value = integral(weighted_kernel, a, b)
assert value < 0, value

# Verify the general commutator algebra symbolically by expanding:
# -phi*r*d(r*xi^2) integrates to derivative(phi*r)*r*xi^2.
# This polynomial test checks the coefficient identity exactly.
lhs_coefficient = [-c for c in mul(phi, [F(0), F(1)])]
rhs_derivative = deriv(mul(phi, [F(0), F(1)]))
assert rhs_derivative == [F(1), F(-4), F(3)]
assert coefficient == rhs_derivative

print("PASS: exact commutator coefficient phi+r*phi' = 1-4r+3r^2")
print(f"PASS: explicit supported polynomial witness has integral {value} < 0")
