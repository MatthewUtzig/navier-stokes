#!/usr/bin/env python3
"""Exact-rational regression for the canonical-pressure H^-1 bridge.

Checks algebraic multiplier normalization and all stated scaling exponents.
It does not prove the analytic Riesz-transform theorem or profile hypotheses.
"""
from fractions import Fraction as Q

# Rank-one pressure multiplier M = xi tensor xi / |xi|^2 has Frobenius norm 1.
vectors = [(1, 0, 0), (1, 2, 3), (-4, 5, 2), (7, -3, 11)]
for xi in vectors:
    norm2 = sum(v * v for v in xi)
    assert norm2 > 0
    frob2 = sum(Q(xi[i] * xi[j], norm2) ** 2
                for i in range(3) for j in range(3))
    assert frob2 == 1

# Exact Cauchy-Schwarz check for pressure contraction xi^T F xi.
matrices = [
    ((1, 2, 0), (2, -3, 1), (0, 1, 4)),
    ((3, -2, 5), (1, 0, 7), (-4, 2, 1)),
]
for xi in vectors:
    n2 = sum(v * v for v in xi)
    for F in matrices:
        contraction = sum(xi[i] * F[i][j] * xi[j]
                          for i in range(3) for j in range(3))
        frob2 = sum(F[i][j] ** 2 for i in range(3) for j in range(3))
        assert contraction ** 2 <= n2 ** 2 * frob2

# |W| <= C r^-1 in 3D gives an L4 radial tail r^(2-4)=r^-2.
assert Q(2) - 4 * Q(1) == -2
assert -2 + 1 == -1  # integrated tail R^-1

# Phi=r^-2 psi; |grad Phi|^2 dy has log-radial weight r^-3.
assert -6 + 3 == -3
annular_gradient_l2_squared_power = Q(-6) + Q(3)  # r^-6 times 3D volume r^3
annular_gradient_l2_power = annular_gradient_l2_squared_power / 2
assert annular_gradient_l2_squared_power == -3
assert annular_gradient_l2_power == Q(-3, 2)  # H^-1 test-gradient norm scales as R^-3/2

# H^-1/H^1 interpolation and 3D Lipschitz embedding.
time_l2 = Q(1, 2)
spatial_linf_power = Q(2, 5)
time_linf = time_l2 * spatial_linf_power
assert time_linf == Q(1, 5)

# Time width A^5, angular cap area A^2, squared amplitude A^2 => mass A^9.
assert 1 / time_linf == 5
assert Q(2) + Q(5) + Q(2) == 9

# S(r)<=C r^-1 gives Z=O(r^-1/9), W=Z/r=O(r^-10/9).
assert Q(1) + Q(1, 9) == Q(10, 9)
l3_radial_power = Q(2) - 3 * Q(10, 9)
assert l3_radial_power == Q(-4, 3) < -1

print("PASS: pressure multiplier normalization, exact contraction bounds, "
      "annular H^-1 scaling, interpolation exponents, and L3 tail.")
