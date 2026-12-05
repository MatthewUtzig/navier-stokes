#!/usr/bin/env python3
"""Exact finite-dimensional state-terminal congruence (reference only)."""
from fractions import Fraction as F
import unittest


def rat(x):
    if isinstance(x, bool) or not isinstance(x, (str,int,F)):
        raise ValueError("exact rational required")
    return F(x)


def mat(x, n, m):
    if len(x)!=n or any(len(row)!=m for row in x):
        raise ValueError("bad matrix shape")
    return [[rat(v) for v in row] for row in x]


def tr(A):
    return [list(row) for row in zip(*A)]


def mm(A,B):
    return [[sum((x*y for x,y in zip(row,col)), F(0))
             for col in tr(B)] for row in A]


def positive_pivots(A):
    if A != tr(A):
        raise ValueError("margin must be symmetric")
    H=[row[:] for row in A]
    pivots=[]
    for j in range(len(H)):
        p=H[j][j]
        if p<=0:
            raise ValueError("margin not strictly positive")
        pivots.append(p)
        for i in range(j+1,len(H)):
            for k in range(j+1,len(H)):
                H[i][k]-=H[i][j]*H[j][k]/p
    return pivots


def inv(A):
    n=len(A)
    W=[row[:] + [F(int(i==j)) for j in range(n)]
       for i,row in enumerate(A)]
    for j in range(n):
        p=next((i for i in range(j,n) if W[i][j]), None)
        if p is None:
            raise ValueError("JN singular: inconsistent with the stated hypotheses")
        W[p],W[j]=W[j],W[p]
        s=W[j][j]
        W[j]=[v/s for v in W[j]]
        for i in range(n):
            if i!=j:
                s=W[i][j]
                W[i]=[x-s*y for x,y in zip(W[i],W[j])]
    return [row[n:] for row in W]


def terminal_margin(L,N,M):
    """a>0 reference implementation. The compatible k is necessarily a."""
    a=len(L)
    if a<1:
        raise ValueError("reference requires a positive slaved dimension")
    b=len(L[0])
    L,N,M=mat(L,a,b),mat(N,a+b,a),mat(M,a,a)
    positive_pivots(M)
    K=[[N[i][j]-sum((L[i][h]*N[a+h][j] for h in range(b)), F(0))
        for j in range(a)] for i in range(a)]
    Ki=inv(K)
    C=mm(mm(tr(Ki),M),Ki)
    pivots=positive_pivots(C)
    if mm(mm(tr(K),C),K)!=M:
        raise ArithmeticError("exact congruence identity failed")
    return {"coordinate_map":K, "slaved_margin":C, "pivots":pivots}


class TerminalTests(unittest.TestCase):
    def test_scalar_tight(self):
        o=terminal_margin([["1/2"]],[[2],[1]],[["3/4"]])
        self.assertEqual(o["coordinate_map"], [[F(3,2)]])
        self.assertEqual(o["slaved_margin"], [[F(1,3)]])

    def test_anisotropic(self):
        M=[[F(2),F(1)],[F(1),F(3)]]
        o=terminal_margin([["1/2"],[-1]],[[1,1],[0,1],[1,0]],M)
        K,C=o["coordinate_map"],o["slaved_margin"]
        self.assertEqual(mm(mm(tr(K),C),K),M)
        self.assertTrue(all(p>0 for p in o["pivots"]))

    def test_no_free_coordinates(self):
        o=terminal_margin([[],[]],[[2,0],[0,3]],[[4,0],[0,9]])
        self.assertEqual(o["slaved_margin"],[[1,0],[0,1]])

    def test_singular_graph_intersection(self):
        with self.assertRaises(ValueError):
            terminal_margin([[2]],[[2],[1]],[[1]])

    def test_nonpositive_or_asymmetric_margin(self):
        for M in [[[0,0],[0,1]],[[1,2],[0,1]],[[1,2],[2,1]]]:
            with self.subTest(M=M), self.assertRaises(ValueError):
                terminal_margin([[],[]],[[1,0],[0,1]],M)

    def test_bad_shapes_and_floats(self):
        for args in [([[0]],[[1,0],[0,1]],[[1,0],[0,1]]),
                     ([[0]],[[1.0],[0]],[[1]]),([[0]],[[1]],[[1]])]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                terminal_margin(*args)


if __name__=="__main__":
    unittest.main(verbosity=2)
