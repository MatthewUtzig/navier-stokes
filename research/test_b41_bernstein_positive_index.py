"""Exact synthetic regressions for correlated polynomial index covers."""
from fractions import Fraction as F
from itertools import product
from random import Random
import unittest

from b41_bernstein_positive_index import SCHEMA, verify
from b41_descartes_index import upper_nonnegative_roots
from b41_adaptive_index_cover import inertia


def fixture(n, terms, b, depth=3, cells=256, threshold=0):
    return dict(schema=SCHEMA, dimension=n,
                terms=[[i,j,p,q,str(F(c))] for i,j,p,q,c in terms],
                threshold=str(F(threshold)), max_nonpositive=b,
                max_depth=depth, max_cells=cells)


class TestIndex(unittest.TestCase):
    def test_rotating_indefinite_no_common_line(self):
        # Endpoints are opposite; determinant strictly negative everywhere.
        t = [(0,0,0,0,-1),(0,0,1,0,2),(0,1,1,0,4),
             (0,1,2,0,-4),(1,1,0,0,1),(1,1,1,0,-2)]
        r = verify(fixture(2,t,1))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["positive_index_lower_bound"],1)
        self.assertFalse(r["full_certificate_verified"])
        self.assertEqual(verify(fixture(2,t,0))["status"],"INCONCLUSIVE")
        self.assertEqual(verify(fixture(2,t,1,depth=0))["status"],"INCONCLUSIVE")
        self.assertEqual(verify(fixture(2,t,1,cells=1))["status"],"INCONCLUSIVE")

    def test_zero_eigenvalues_and_threshold(self):
        t = [(0,0,0,0,1),(1,1,2,0,1)]
        self.assertEqual(verify(fixture(2,t,1))["status"],"CERTIFIED")
        self.assertEqual(verify(fixture(2,t,0))["status"],"INCONCLUSIVE")
        self.assertEqual(verify(fixture(2,t,1,threshold=1))["status"],"INCONCLUSIVE")

    def test_local_sign_completion(self):
        # Real-rooted P(t)=prod(t-r); let each zero coefficient have any sign.
        for roots in product((-2,-1,0,1,2),repeat=4):
            p=[F(1)]
            for r in roots:
                q=[F(0)]*(len(p)+1)
                for i,c in enumerate(p):
                    q[i]+=c
                    q[i+1]-=r*c
                p=q
            box=[(c,c) if c else (F(-1),F(1)) for c in p]
            self.assertEqual(upper_nonnegative_roots(box),sum(r>=0 for r in roots))

    def test_constant_matrices_against_exact_inertia(self):
        rng=Random(41)
        for n in range(1,5):
            for _ in range(30):
                a=[[0]*n for _ in range(n)]
                for i in range(n):
                    for j in range(i,n):
                        a[i][j]=a[j][i]=rng.randrange(-3,4)
                t=[(i,j,0,0,a[i][j]) for i in range(n) for j in range(i,n)]
                pos,neg,zero=inertia(a)
                for b in range(n):
                    r=verify(fixture(n,t,b,depth=0))
                    self.assertEqual(r["status"]=="CERTIFIED",neg+zero<=b)

    def test_correlated_full_rank_gram(self):
        # Y columns: 2(1-x,x) and (1/2)(-x,1-x).
        # C=I-YY^T. One singular value is >1, other <1.
        t=[(0,0,0,0,-3),(0,0,1,0,8),(0,0,2,0,F(-17,4)),
           (0,1,1,0,F(-15,4)),(0,1,2,0,F(15,4)),
           (1,1,0,0,F(3,4)),(1,1,1,0,F(1,2)),(1,1,2,0,F(-17,4))]
        self.assertEqual(verify(fixture(2,t,1))["status"],"CERTIFIED")

    def test_invalid(self):
        for b in (-1,True,2):
            with self.assertRaises(ValueError):
                verify(fixture(2,[],b))
        d=fixture(4,[(0,0,4,0,1)],1)
        with self.assertRaises(ValueError):
            verify(d)
        d=fixture(2,[(0,0,0,0,1),(0,0,0,0,2)],1)
        with self.assertRaises(ValueError):
            verify(d)


if __name__=="__main__":
    unittest.main()
