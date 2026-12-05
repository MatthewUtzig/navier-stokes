#!/usr/bin/env python3
"""Exact-rational checks of the 3D strain/vorticity matrix decomposition."""
from fractions import Fraction as Q
from itertools import product

def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

def add(a,b):
    return [[a[i][j]+b[i][j] for j in range(3)] for i in range(3)]

def tr(a):
    return sum(a[i][i] for i in range(3))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def test_matrix_decomposition_and_stretching_sign():
    for a,b,c,d,e in product(range(-2,3), repeat=5):
        S=[[Q(a),Q(b),Q(c)],[Q(b),Q(d),Q(e)],[Q(c),Q(e),Q(-a-d)]]
        for x,y,z in [(Q(1),Q(2),Q(-1)),(Q(0),Q(1),Q(2)),(Q(-2),Q(1),Q(3))]:
            w=(x,y,z)
            K=[[Q(0),-z/2,y/2],[z/2,Q(0),-x/2],[-y/2,x/2,Q(0)]]
            K2=mm(K,K)
            w_outer=[[w[i]*w[j] for j in range(3)] for i in range(3)]
            rhs=[[ (w_outer[i][j] - (dot(w,w) if i==j else 0))/4 for j in range(3)] for i in range(3)]
            assert K2 == rhs
            assert tr(mm(S,K2)) == dot(w, tuple(sum(S[i][j]*w[j] for j in range(3)) for i in range(3)))/4
            G=add(S,K)
            G3=mm(mm(G,G),G)
            S3=mm(mm(S,S),S)
            assert tr(G3) == tr(S3)+3*tr(mm(S,K2))

if __name__ == "__main__":
    test_matrix_decomposition_and_stretching_sign()
    print("PASS: exact rational matrix identities across 3125 strain matrices and 3 vorticities")
