"""Bounded exact-rational regressions; no external dependencies."""
from fractions import Fraction as F
from itertools import product
import unittest
from check_b41_lifted_schur import certificate, spd

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

class Tests(unittest.TestCase):
    def test_projected_correlation(self):
        M,w = certificate([2,F(1,4)], [[1,1],[1,-1]], [[0],[0]],
                          [[1],[0]], [[F(3,2)],[0]], F(1,4), 2)
        self.assertEqual(M, [[F(3,4),F(1,4)],[F(1,4),F(3,4)]])
        self.assertEqual(w, [F(1,3)])
        self.assertTrue(spd(M))

    def test_zero_radius_exact(self):
        M,w = certificate([2,3],eye(2),[[1],[1]],[[0],[0]],[[0],[0]])
        self.assertEqual(M, [[1,-1],[-1,2]])
        self.assertEqual(w,[1])

    def test_nonzero_center_all_vertices(self):
        d = [4,5,6]
        K = [[1,0],[1,1],[0,1]]
        C = [[F(1,3),0],[F(1,5),F(-1,3)],[0,F(1,4)]]
        R = [[F(1,10),0],[F(1,10),F(1,10)],[0,F(1,10)]]
        A = [[F(1,4),0],[F(1,4),F(1,4)],[0,F(1,4)]]
        M,w = certificate(d,K,C,R,A,F(1,2),2)
        positions = [(i,j) for i in range(3) for j in range(2) if R[i][j]]
        for signs in product([-1,1], repeat=len(positions)):
            Y=[row[:] for row in C]
            for (i,j),sign in zip(positions,signs):
                Y[i][j]+=sign*R[i][j]
            Z=[[sum(Y[i][j]*K[i][p] for i in range(3))
                for p in range(2)] for j in range(2)]
            H=[[sum(d[i]*K[i][p]*K[i][q] for i in range(3))
                -sum(Z[j][p]*Z[j][q] for j in range(2))
                for q in range(2)] for p in range(2)]
            E=[[H[p][q]-M[p][q] for q in range(2)] for p in range(2)]
            self.assertGreaterEqual(E[0][0],0)
            self.assertGreaterEqual(E[1][1],0)
            self.assertGreaterEqual(E[0][0]*E[1][1]-E[0][1]**2,0)

    def test_W_boundary(self):
        with self.assertRaisesRegex(ValueError,"W"):
            certificate([3],[[1]],[[0]],[[1]],[[1]])

    def test_margin_boundary(self):
        with self.assertRaisesRegex(ValueError,"residual"):
            certificate([2],[[1]],[[0]],[[1]],[[2]])

    def test_dependent_basis(self):
        with self.assertRaisesRegex(ValueError,"residual"):
            certificate([3,3],[[1,1],[1,1]],[[0],[0]],[[0],[0]],[[0],[0]])

    def test_malformed(self):
        for r,a in [(-1,1),(1,0),(1,-1),(0,1),(0.1,1),(True,1)]:
            with self.subTest(r=r,a=a), self.assertRaises(ValueError):
                certificate([3],[[1]],[[0]],[[r]],[[a]])
        with self.assertRaises(ValueError):
            certificate([3],[[1]],[[0]],[[0,0]],[[0]])
        with self.assertRaises(ValueError):
            certificate([3],[[1]],[[0]],[[0]],[[0]],required=2)

    def test_spd_zero_and_negative(self):
        self.assertFalse(spd([[F(0),F(1)],[F(1),F(0)]]))
        self.assertFalse(spd([[F(1),F(1)],[F(1),F(1)]]))
        self.assertFalse(spd([[F(-1)]]))

if __name__=="__main__":
    unittest.main(verbosity=2)
