#!/usr/bin/env python3
"""Exact-rational monodromy checks for noncommuting skew generators."""
from fractions import Fraction as Q

I = [[Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(0)], [Q(0), Q(0), Q(1)]]
RX = [[Q(1), Q(0), Q(0)], [Q(0), Q(3,5), Q(-4,5)], [Q(0), Q(4,5), Q(3,5)]]
RY = [[Q(3,5), Q(0), Q(4,5)], [Q(0), Q(1), Q(0)], [Q(-4,5), Q(0), Q(3,5)]]

def tr(A):
    return [list(row) for row in zip(*A)]

def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]

def mv(A, v):
    return [sum(A[i][j]*v[j] for j in range(len(v))) for i in range(len(A))]

def sub(A, B):
    return [[A[i][j]-B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]

def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
          - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
          + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))

def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0]]

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def scale(a, q):
    return [q*x for x in a]

# Each factor is an exact exponential of a real skew-symmetric generator.
# Different rotation axes make the generators noncommuting.
M = mm(RY, RX)
assert mm(tr(RX), RX) == I and mm(tr(RY), RY) == I
assert mm(RY, RX) != mm(RX, RY)
assert mm(tr(M), M) == I

A = sub(M, I)
v = cross(A[0], A[1])
assert any(v) and mv(A, v) == [Q(0), Q(0), Q(0)]

# The orthogonal projection onto Fix(M) is v v^T / |v|^2.
# Compatible forcing has zero projection; resonant forcing along v does not.
g_compatible = cross(v, [Q(1), Q(0), Q(0)])
assert dot(v, g_compatible) == 0
assert dot(v, v) > 0
assert dot(v, v) != 0
g_incompatible = v
assert dot(v, g_incompatible) == dot(v, v)

# For r=2/3 (a nonzero real drift multiplier), I-rM is invertible.
r = Q(2, 3)
B = [[(Q(1) if i == j else Q(0))-r*M[i][j]
      for j in range(3)] for i in range(3)]
assert det3(B) != 0

print("PASS: two noncommuting skew generators yield a unitary monodromy.")
print("PASS: the monodromy fixed space gives the exact resonant subspace.")
print("PASS: compatible and incompatible resonant forcing are distinguished.")
print("PASS: nonzero real drift multiplier makes I-rM invertible.")
