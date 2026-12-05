"""Sparse exact component, trace, dominance and ambient inertia tests."""
from fractions import Fraction as F
from itertools import product
from random import Random
import unittest
from b41_sparse_weighted_inertia import certify_sparse_weighted
from test_b41_weighted_gram_inertia import bad_index


def col(weight,entries):
    return {"weight":weight,"entries":entries}


def point_columns(Z,w):
    return [col((a,a),[(i,Z[i][j],Z[i][j]) for i in range(len(Z)) if Z[i][j]])
            for j,a in enumerate(w)]


class SparseTests(unittest.TestCase):
    def test_many_columns_small_ambient(self):
        cols=[col(("1/1000","1/1000"),[(0,1,1)]) for _ in range(256)]
        r=certify_sparse_weighted([1,1],cols,0,F(1,2))
        self.assertTrue(r["pass"])
        self.assertEqual(r["components"][0]["bounds"]["ambient"],0)
        self.assertEqual(r["active_column_count"],256)
        self.assertEqual(r["positive_dimension_lower"],2)

    def test_disjoint_support(self):
        cols=[]
        for k in range(32):
            cols.extend([col((1,1),[(2*k,2,2),(2*k+1,2,2)]),
                         col((1,1),[(2*k,1,1),(2*k+1,1,1)])])
        r=certify_sparse_weighted([1]*64,cols,32,1)
        self.assertTrue(r["pass"])
        self.assertEqual(r["bad_index_upper"],32)
        self.assertEqual(len(r["components"]),32)
        self.assertEqual(r["positive_dimension_lower"],32)

    def test_large_component_dominance_witness(self):
        cols=[col((1,1),[(i,F(1,10),F(1,10)),((i+1)%10,F(1,10),F(1,10))])
              for i in range(10)]
        r=certify_sparse_weighted([1]*10,cols,0,F(1,2))
        self.assertTrue(r["pass"])
        self.assertEqual(r["components"][0]["bounds"]["dominance"],0)
        cols[0]["entries"][0]=(0,10,10)
        a=certify_sparse_weighted([1]*10,cols,1,F(1,2))
        b=certify_sparse_weighted([1]*10,cols,1,F(1,2),omit_rows=[0])
        self.assertEqual(a["bad_index_upper"],2)
        self.assertFalse(a["pass"])
        self.assertEqual(b["bad_index_upper"],1)
        self.assertTrue(b["pass"])

    def test_threshold_equality_and_zero(self):
        r=certify_sparse_weighted([1,1],[col((4,4),[(0,"1/2","1/2")]),
                                         col((0,0),[(1,999,999)])],0,1)
        self.assertEqual(r["bad_index_upper"],1)
        self.assertFalse(r["pass"])
        self.assertEqual(r["active_column_count"],1)

    def test_exact_rectangular(self):
        rng=Random(605)
        for n,m in [(2,9),(4,12),(5,3),(10,2),(1,20)]:
            for _ in range(16):
                d=[F(rng.randint(1,5),2) for i in range(n)]
                Z=[[F(rng.randint(-3,3),3) for j in range(m)] for i in range(n)]
                w=[F(rng.randint(0,8),3) for j in range(m)]
                tau=F(rng.randint(1,4),4)
                r=certify_sparse_weighted(d,point_columns(Z,w),0,tau)
                self.assertEqual(r["bad_index_upper"],bad_index(d,Z,w,tau))

    def test_interval_samples(self):
        rng=Random(606)
        for _ in range(12):
            n,m=2,3
            d=[F(1),F(2)]
            box=[]
            for i in range(n):
                row=[]
                for j in range(m):
                    a=F(rng.randint(-3,3),2)
                    row.append((a,a+F(1,4)))
                box.append(row)
            w=[(F(0),F(2)),(F(1,3),F(4,3)),(F(1),F(1))]
            cols=[col(w[j],[(i,*box[i][j]) for i in range(n)]) for j in range(m)]
            r=certify_sparse_weighted(d,cols,0,F(3,4))
            for v in product(*(a for row in box for a in row),*w):
                self.assertLessEqual(bad_index(d,[v[:3],v[3:6]],v[6:],F(3,4)),
                                     r["bad_index_upper"])

    def test_reject_malformed(self):
        cases=[col((-1,0),[]),col((1,0),[]),col((0,0),[(0,2,1)]),
               col((1,1),[(0,0,0),(0,1,1)]),col((1,1),[(1,0,1)]),
               col((1,1),[(False,0,1)]),col((1,1),[(0,0.0,1)])]
        for c in cases:
            with self.assertRaises(ValueError):
                certify_sparse_weighted([1],[c],0,1)
        with self.assertRaises(ValueError):
            certify_sparse_weighted([1]*4097,[],0,1)
        with self.assertRaises(ValueError):
            certify_sparse_weighted([1],[col((0,0),[])]*8193,0,1)
        with self.assertRaises(ValueError):
            certify_sparse_weighted([1],[],0,1,omit_rows=[0,0])

if __name__=="__main__":
    unittest.main()
