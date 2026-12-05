#!/usr/bin/env python3
"""Exact-rational matrix checks for the periodic monodromy H1 resolvent."""
from fractions import Fraction as Q

I = [[Q(1), Q(0), Q(0)],
     [Q(0), Q(1), Q(0)],
     [Q(0), Q(0), Q(1)]]
RX = [[Q(1), Q(0), Q(0)],
      [Q(0), Q(3, 5), Q(-4, 5)],
      [Q(0), Q(4, 5), Q(3, 5)]]
RY = [[Q(3, 5), Q(0), Q(4, 5)],
      [Q(0), Q(1), Q(0)],
      [Q(-4, 5), Q(0), Q(3, 5)]]

def tr(A):
    return [list(row) for row in zip(*A)]

def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]

def mv(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v)))
            for i in range(len(A))]

def sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def norm2(v):
    return dot(v, v)

def cross(a, b):
    return [a[1]*b[2] - a[2]*b[1],
            a[2]*b[0] - a[0]*b[2],
            a[0]*b[1] - a[1]*b[0]]

def solve(A, b):
    n = len(b)
    aug = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if aug[i][col]), None)
        assert pivot is not None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [x / scale for x in aug[col]]
        for i in range(n):
            if i == col:
                continue
            factor = aug[i][col]
            aug[i] = [aug[i][j] - factor * aug[col][j]
                      for j in range(n + 1)]
    return [aug[i][-1] for i in range(n)]

# A product of rotations about distinct axes gives a noncommuting,
# exact-rational SO(3) monodromy with a one-dimensional fixed space.
M = mm(RY, RX)
assert mm(tr(RX), RX) == I
assert mm(tr(RY), RY) == I
assert mm(RY, RX) != mm(RX, RY)
assert mm(tr(M), M) == I

A = sub(I, M)
v = cross(A[0], A[1])
assert any(v) and mv(A, v) == [Q(0), Q(0), Q(0)]
assert mv(tr(A), v) == [Q(0), Q(0), Q(0)]

# Exact monodromy gap identity:
# (I-rM)^T(I-rM) = (1-r)^2 I + r(I-M)^T(I-M).
r = Q(2, 3)
B = sub(I, [[r*x for x in row] for row in M])
lhs = mm(tr(B), B)
ATA = mm(tr(A), A)
rhs = [[(1-r)**2 * I[i][j] + r * ATA[i][j]
        for j in range(3)] for i in range(3)]
assert lhs == rhs

# Nonresonant boundary solve and the universal sigma_min >= 1-r bound.
G = [Q(1, 3), Q(-2, 5), Q(4, 7)]
MG = mv(M, G)
rhs_vec = [r*x for x in MG]
c0 = solve(B, rhs_vec)
assert mv(B, c0) == rhs_vec
assert (1-r)**2 * norm2(c0) <= r*r * norm2(G)

# Resonant case: compatibility is exactly orthogonality to Fix(M).
G_ok = cross(v, [Q(1), Q(0), Q(0)])
assert dot(v, G_ok) == 0
MG_ok = mv(M, G_ok)
# Two independent rows of I-M plus the gauge v dot c0 = 0.
C = [A[0], A[1], v]
c0_res = solve(C, [MG_ok[0], MG_ok[1], Q(0)])
assert mv(A, c0_res) == MG_ok
assert dot(v, c0_res) == 0

# On the orthogonal complement of the fixed axis, this SO(3) rotation
# has a single positive singular value gamma. Check it on two directions.
e1 = [Q(1), Q(0), Q(0)]
x1 = cross(v, e1)
x2 = cross(v, x1)
assert any(x1) and any(x2)
assert dot(v, x1) == 0 and dot(v, x2) == 0
Ax1, Ax2 = mv(A, x1), mv(A, x2)
gamma2 = norm2(Ax1) / norm2(x1)
assert gamma2 > 0
assert norm2(Ax2) * norm2(x1) == norm2(Ax1) * norm2(x2)
assert gamma2 * norm2(c0_res) <= norm2(G_ok)

# Incompatible forcing along the fixed axis cannot be in Range(I-M).
G_bad = v
assert dot(v, mv(M, G_bad)) == norm2(v)
for basis in I:
    assert dot(v, mv(A, basis)) == 0

print("PASS: exact unitary monodromy gap identity.")
print("PASS: nonresonant boundary solve and universal gap bound.")
print("PASS: resonant compatibility and normalized solution.")
print("PASS: reduced monodromy gap on the fixed-space complement.")
print("PASS: incompatible forcing on the fixed space is rejected.")
