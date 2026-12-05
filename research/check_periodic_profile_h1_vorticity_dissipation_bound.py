#!/usr/bin/env python3
"""Algebraic/numerical checks for the periodic H1 vorticity estimate.

This checks finite-dimensional strain identities, coefficient bookkeeping,
and the one-sided periodic derivative lemma. It does not prove the PDE
integrations by parts or certify profile bounds.
"""
from fractions import Fraction as F
import math


def norm_sq(matrix):
    return sum(x * x for row in matrix for x in row)


def vector_norm_sq(vector):
    return sum(x * x for x in vector)


def matvec(matrix, vector):
    return [sum(matrix[i][j] * vector[j] for j in range(3)) for i in range(3)]


def periodic_sup_bound(alpha, beta, period, mean_value):
    if alpha == 0:
        return mean_value + beta * period / 2
    return (
        (alpha * period * mean_value + beta * period)
        / (1 - math.exp(-alpha * period))
        - beta / alpha
    )


# Verify K Omega = 0 for a trace-free velocity-gradient matrix.
# A_ij = partial_j W_i; S=(A+A^T)/2; K=(A-A^T)/2.
A = [
    [F(1), F(2), F(3)],
    [F(4), F(-2), F(5)],
    [F(6), F(7), F(1)],
]
assert sum(A[i][i] for i in range(3)) == 0
S = [[(A[i][j] + A[j][i]) / 2 for j in range(3)] for i in range(3)]
K = [[(A[i][j] - A[j][i]) / 2 for j in range(3)] for i in range(3)]
omega = [A[2][1] - A[1][2], A[0][2] - A[2][0], A[1][0] - A[0][1]]
assert matvec(K, omega) == [F(0), F(0), F(0)]
assert matvec(A, omega) == matvec(S, omega)


# The advective H1 contraction only sees the symmetric strain:
# for symmetric G, A:G = S:G because K:G=0.
G = [
    [F(2), F(1), F(0)],
    [F(1), F(3), F(2)],
    [F(0), F(2), F(4)],
]
assert all(G[i][j] == G[j][i] for i in range(3) for j in range(3))
contract_A = sum(A[k][j] * G[j][k] for j in range(3) for k in range(3))
contract_S = sum(S[k][j] * G[j][k] for j in range(3) for k in range(3))
assert contract_A == contract_S


# The similarity drift contributes -D/4 in d=3; +Omega contributes +D.
dimension = 3
drift_before_half = F(1) - F(dimension, 2)
drift_contribution = drift_before_half / 2
net_similarity_coefficient = F(1) + drift_contribution
assert drift_before_half == F(-1, 2)
assert drift_contribution == F(-1, 4)
assert net_similarity_coefficient == F(3, 4)


# Exact Young inequality:
# M_S sqrt(B) sqrt(E) <= (nu/2) E + (M_S^2 B)/(2 nu).
nu, M_S, B_star = F(3, 2), F(2, 3), F(5, 4)
a, b = F(2, 3), M_S * F(5, 4)  # a=sqrt(E), b=M_S*sqrt(B)
young_gap = nu * a * a / 2 + b * b / (2 * nu) - a * b
assert young_gap == (nu * a - b) ** 2 / (2 * nu)
assert young_gap >= 0


# alpha/beta definitions from the certified strain and enstrophy envelopes.
M_S_float, B_star_float, viscosity = 1.0, 4.0, 2.0
alpha = max(2 * M_S_float - 1.5, 0.0)
beta = M_S_float * M_S_float * B_star_float / viscosity
assert math.isclose(alpha, 0.5)
assert math.isclose(beta, 2.0)
assert max(2 * 0.5 - 1.5, 0.0) == 0.0


# Smooth periodic test profile D(s)=2+cos(s), period 2*pi.
# Its mean is 2 and maximum is 3.
period = 2 * math.pi
mean_D = 2.0
max_D = 3.0
for alpha_test, beta_test in ((0.0, 1.0), (1.0, 0.1)):
    bound = periodic_sup_bound(alpha_test, beta_test, period, mean_D)
    for index in range(4096):
        s = period * index / 4096
        D = 2.0 + math.cos(s)
        D_prime = -math.sin(s)
        assert D_prime <= alpha_test * D + beta_test + 1e-12
    assert max_D <= bound + 1e-12

# Degenerate case: D is constant when alpha=beta=0.
assert math.isclose(periodic_sup_bound(0.0, 0.0, period, 2.0), 2.0)


# Pointwise consequence D^(3/2) <= sqrt(D_*) D for 0 <= D <= D_*.
D_star = 9.0
for D in (0.0, 0.25, 1.0, 4.0, 9.0):
    assert D ** 1.5 <= math.sqrt(D_star) * D + 1e-12

print("PASS: skew vorticity annihilation K Omega = 0")
print("PASS: advective H1 term sees symmetric strain only")
print("PASS: three-dimensional similarity-drift coefficient")
print("PASS: exact Young inequality bookkeeping")
print("PASS: alpha/beta strain-envelope definitions")
print("PASS: periodic one-sided derivative supremum lemma")
print("PASS: temporal L^(3/2) consequence")
