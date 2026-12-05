"""Exact point and interval regressions for Schur-inertia refinement."""
from fractions import Fraction as F
from itertools import product
from random import Random
import unittest
from b41_interval_schur_inertia import bound_shift_matrix, certify
from test_b41_descartes_index import inertia, point, gram_shift


class SchurTests(unittest.TestCase):
    def test_strict_separation(self):
        r=certify([1,1], [[(2,10),(0,0)],[(0,0),("1/2","1/2")]],1,1)
        self.assertEqual(r["direct_bad_upper"],2)
        self.assertEqual(r["schur_bad_upper"],1)
        self.assertTrue(r["pass"])

    def test_indefinite_pivot(self):
        a=(F(-1,10),F(1,10))
        b=(F(1),F(2))
        r=bound_shift_matrix([[a,b],[b,a]])
        self.assertEqual(r["pivots"],["indefinite-2"])
        self.assertEqual(r["bad_index_upper"],1)
        self.assertEqual(r["remaining_dimension"],0)

    def test_zero_and_singular(self):
        r=bound_shift_matrix(point([[0,0],[0,0]]))
        self.assertEqual(r["bad_index_upper"],2)
        self.assertEqual(r["pivots"],[])
        r=bound_shift_matrix(point([[1,1],[1,1]]))
        self.assertEqual(r["bad_index_upper"],1)
        self.assertEqual(r["remaining_dimension"],1)
        self.assertEqual(r["strict_positive_pivots"],1)

    def test_exact_inertia(self):
        rng=Random(547)
        for m in range(1,6):
            for _ in range(32):
                A=[[F(0) for j in range(m)] for i in range(m)]
                for i in range(m):
                    for j in range(i,m):
                        A[i][j]=A[j][i]=F(rng.randint(-3,3),2)
                _,q,z=inertia(A)
                r=bound_shift_matrix(point(A))
                self.assertEqual(r["bad_index_upper"],q+z)

    def test_symmetric_box_corners(self):
        rng=Random(548)
        m=3
        I=[(i,j) for i in range(m) for j in range(i,m)]
        for _ in range(20):
            A=[[None]*m for _ in range(m)]
            for i,j in I:
                a=F(rng.randint(-6,6),3)
                b=a+F(rng.randint(0,2),5)
                A[i][j]=A[j][i]=(a,b)
            r=bound_shift_matrix(A)
            for v in product(*(A[i][j] for i,j in I)):
                P=[[None]*m for _ in range(m)]
                for (i,j),a in zip(I,v):
                    P[i][j]=P[j][i]=a
                _,q,z=inertia(P)
                self.assertLessEqual(q+z,r["bad_index_upper"])

    def test_b41_combination(self):
        rng=Random(549)
        for _ in range(8):
            d=[F(1),F(2)]
            Y=[]
            for i in range(2):
                row=[]
                for j in range(3):
                    a=F(rng.randint(-5,5),3)
                    row.append((a,a+F(1,5)))
                Y.append(row)
            r=certify(d,Y,1,F(4,5))
            self.assertLessEqual(r["bad_index_upper"],r["direct_bad_upper"])
            for v in product(*(a for row in Y for a in row)):
                P=[v[:3],v[3:]]
                _,q,z=inertia(gram_shift(d,P,F(4,5)))
                self.assertLessEqual(q+z,r["bad_index_upper"])

    def test_invalid_matrix(self):
        for A in [[[(1,-1)]],
                  [[(0,0),(1,1)],[(2,2),(0,0)]],
                  [[(0,0)]*7]*7,
                  [[(0,0.1)]]]:
            with self.assertRaises(ValueError):
                bound_shift_matrix(A)


if __name__=="__main__":
    unittest.main(verbosity=2)
