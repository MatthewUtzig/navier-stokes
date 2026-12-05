#!/usr/bin/env python3
"""Exact signed-center projected B.41 sufficient test (reference only)."""
from fractions import Fraction as F
from itertools import product
import unittest


def rat(x):
    if isinstance(x, bool) or not isinstance(x, (int, str, F)):
        raise ValueError("exact rationals required")
    return F(x)


def mat(x, n, m):
    if len(x) != n or any(len(row) != m for row in x):
        raise ValueError("bad dimensions")
    return [[rat(v) for v in row] for row in x]


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))


def ldl_pivots(M):
    """Positive leading pivots are equivalent to SPD."""
    A = [row[:] for row in M]
    pivots = []
    for i in range(len(A)):
        p = A[i][i]
        if p <= 0:
            raise ValueError("sufficient positivity test failed")
        pivots.append(p)
        for j in range(i+1, len(A)):
            for k in range(i+1, len(A)):
                A[j][k] -= A[j][i]*A[i][k]/p
    return pivots


def certify(d, a, N, C, radii, w):
    d = list(map(rat, d))
    n = len(d)
    if not n or min(d) <= 0 or len(N) != n or len(C) != n:
        raise ValueError("bad diagonal or dimensions")
    k, m = len(N[0]), len(C[0])
    if type(a) is not int or not 0 <= a <= k or not 1 <= k <= n:
        raise ValueError("bad positive dimension target")
    N, C, radii = mat(N, n, k), mat(C, n, m), mat(radii, n, m)
    if any(v < 0 for row in radii for v in row):
        raise ValueError("negative radius")
    w = list(map(rat, w))
    if len(w) != k or min(w) <= 0:
        raise ValueError("bad weights")
    B = [[sum((C[h][j]*N[h][i] for h in range(n)), F(0))
          for i in range(k)] for j in range(m)]
    E = [[sum((radii[h][j]*abs(N[h][i]) for h in range(n)), F(0))
          for i in range(k)] for j in range(m)]
    A = [[abs(v) for v in row] for row in B]
    Ew, Aw = [dot(row,w) for row in E], [dot(row,w) for row in A]
    p = [sum((A[j][i]*Ew[j]+E[j][i]*(Aw[j]+Ew[j])
              for j in range(m)), F(0))/w[i] for i in range(k)]
    M = [[sum((d[h]*N[h][i]*N[h][l] for h in range(n)), F(0))
          - sum((row[i]*row[l] for row in B), F(0))
          - (p[i] if i == l else 0) for l in range(k)] for i in range(k)]
    return {"dimension": k, "lower_matrix": M, "pivots": ldl_pivots(M)}


class SignedTests(unittest.TestCase):
    def test_strict_improvement_and_all_corners(self):
        C = [[F(3,5),F(3,5)],[F(3,5),F(-3,5)]]
        r = [[F(1,100)]*2 for _ in range(2)]
        M = certify([1,1], 2, [[1,0],[0,1]], C,r,[1,1])["lower_matrix"]
        self.assertEqual(M, [[F(579,2500),0],[0,F(579,2500)]])
        self.assertLess(1-4*F(61,100)**2, 0)
        for signs in product([-1,1], repeat=4):
            Y = [[C[i][j]+signs[2*i+j]*r[i][j] for j in range(2)]
                 for i in range(2)]
            Q = [[int(i==j)-dot(Y[i],Y[j])-M[i][j] for j in range(2)]
                 for i in range(2)]
            self.assertGreaterEqual(Q[0][0], 0)
            self.assertGreaterEqual(Q[1][1], 0)
            self.assertGreaterEqual(Q[0][0]*Q[1][1]-Q[0][1]**2, 0)

    def test_exact_signed_center(self):
        out = certify([1,1], 2, [[1,0],[0,1]],
                      [["3/5","3/5"],["3/5","-3/5"]], [[0,0],[0,0]],[1,1])
        self.assertEqual(out["pivots"], [F(7,25)]*2)

    def test_nonorthogonal_basis(self):
        out = certify([2,3], 2, [[1,1],[0,1]], [[],[]], [[],[]], [1,1])
        self.assertEqual(out["pivots"], [2,3])

    def test_strict_boundary(self):
        with self.assertRaises(ValueError):
            certify([1], 1, [[1]], [[0]], [[1]], [1])

    def test_dependent_basis(self):
        with self.assertRaises(ValueError):
            certify([1,1], 2, [[1,1],[0,0]], [[],[]], [[],[]], [1,1])

    def test_invalid_inputs(self):
        args = [[1],1,[[1]],[[0]],[[0]],[1]]
        for i,v in [(0,[0]),(0,[1.0]),(1,2),(2,[]),(3,[[0,0]]),
                    (4,[[-1]]),(5,[0])]:
            bad = args[:]
            bad[i]=v
            with self.subTest(i=i,v=v), self.assertRaises(ValueError):
                certify(*bad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
