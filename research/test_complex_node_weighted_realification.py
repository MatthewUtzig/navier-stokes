"""Exact regressions for weighted complex-to-real local slack checks."""
from fractions import Fraction as F
from random import Random
import copy
import unittest
from b41_descartes_index import ZERO
from complex_node_weighted_realification import (
    certify_complex_node, sqrt_upper, coordinate_matrix, real_restriction,
    split_column, hermitian, cgram,
)


def ri(x):
    return [x,x]


def ci(a=0,b=0):
    return [ri(a),ri(b)]


def fixture():
    # t=2 is intentionally not a square; z=y0-i*y1.
    # M = delta - |f|^2 = 3/4, base=0.
    return {"n_real":2,"coords":[[0,1,-1]],"factor":ri(2),
            "input":[[ci("3/4")]],"base":[[ci()]],"pivots":[0],
            "pivot_value":[ri(1)],"weight":[ri(1)],"radius":[ri(0)],
            "positive_columns":[],"negative_columns":[[ci("1/2")]]}


def exact(pair):
    return pair[0][0],pair[1][0]


def plus(a,b):
    return a[0]+b[0],a[1]+b[1]


def prod(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def star(a):
    return a[0],-a[1]


def total(terms):
    s=(F(0),F(0))
    for a in terms:
        s=plus(s,a)
    return s


class ComplexTests(unittest.TestCase):
    def test_non_square_factor(self):
        r=certify_complex_node(fixture())
        self.assertEqual(r["slack_lower"],[F(2),F(2)])
        self.assertEqual(r["negative_columns"],[[(F(1,2),F(1,2)),ZERO],
                                                 [ZERO,(F(1,2),F(1,2))]])
        self.assertEqual(r["column_weights"],[(F(2),F(2))]*2)
        self.assertEqual(r["row_cost_upper"],[0])
        self.assertEqual(r["real_input"],[[(F(3,2),F(3,2)),ZERO],
                                           [ZERO,(F(3,2),F(3,2))]])
        self.assertFalse(r["actual_node_enclosures_verified"])

    def test_nonpoint_and_threshold(self):
        d=fixture()
        d["input"]=[[ci("1/2")]]
        d["factor"]=[2,3]
        d["negative_columns"]=[[[["1/2","3/5"],ri(0)]]]
        d["radius"]=[ri("1/4")]
        r=certify_complex_node(d)
        self.assertEqual(r["row_cost_upper"],[F(1,4)])
        self.assertEqual(r["slack_lower"],[F(3,2),F(3,2)])
        self.assertEqual(r["column_weights"],[(F(2),F(3))]*2)
        d["radius"]=[ri("1/5")]
        with self.assertRaisesRegex(ValueError,"radius exceeded"):
            certify_complex_node(d)

    def test_shared_real_coordinate(self):
        d={"n_real":1,"coords":[[0,None,1],[None,0,-1]],"factor":ri(3),
           "input":[[ci(2),ci()],[ci(),ci(4)]],"base":[[ci(),ci()],[ci(),ci()]],
           "pivots":[0,1],"pivot_value":[ri(2),ri(4)],
           "weight":[ri(1),ri(1)],"radius":[ri(0),ri(0)],
           "positive_columns":[],"negative_columns":[]}
        r=certify_complex_node(d)
        self.assertEqual(r["pivot_image"],[0])
        self.assertEqual(r["slack_lower"],[18])
        self.assertEqual(r["real_input"],[[(F(18),F(18))]])

    def test_point_identities(self):
        rng=Random(588)
        for _ in range(64):
            n,m=3,3
            coords=[[0,1,-1],[1,2,1],[0,2,1]]
            E=coordinate_matrix(coords,n,m,set(range(n)))
            A=[[ci() for j in range(n)] for i in range(n)]
            for i in range(n):
                A[i][i]=ci(rng.randint(-5,5))
                for j in range(i+1,n):
                    a,b=rng.randint(-5,5),rng.randint(-5,5)
                    A[i][j],A[j][i]=ci(a,b),ci(a,-b)
            M=hermitian(A,n)
            R=real_restriction(E,M)
            f=[(F(rng.randint(-4,4),3),F(rng.randint(-4,4),3)) for i in range(n)]
            col=[ci(a,b) for a,b in f]
            col=[(tuple(a),tuple(b)) for a,b in col]
            re,im=split_column(E,col)
            y=[F(rng.randint(-5,5),3) for k in range(m)]
            z=[total(prod(exact(E[i][k]),(y[k],F(0))) for k in range(m)) for i in range(n)]
            lhs=total(prod(prod(star(z[i]),exact(M[i][j])),z[j])
                      for i in range(n) for j in range(n))
            rhs=sum(y[i]*R[i][j][0]*y[j] for i in range(m) for j in range(m))
            self.assertEqual(lhs,(rhs,0))
            c=total(prod(star(f[i]),z[i]) for i in range(n))
            self.assertEqual(c[0]**2+c[1]**2,
                             sum(re[k][0]*y[k] for k in range(m))**2+
                             sum(im[k][0]*y[k] for k in range(m))**2)

    def test_sqrt_outward(self):
        for a in range(25):
            for b in range(1,12):
                q=F(a,b)
                u=sqrt_upper(q)
                self.assertGreaterEqual(u*u,q)
                self.assertLessEqual((u-F(1,2**32))**2,q) if u>=F(1,2**32) else None
        self.assertEqual(sqrt_upper(F(9,49)),F(3,7))

    def test_reject_bad_input(self):
        mutations=[
            ("coords",[[0,0,1]]),("coords",[[0,1,0]]),
            ("coords",[[0,2,1]]),("factor",[-1,2]),
            ("input",[[ci(1,1)]]),("weight",[[0,1]]),
            ("radius",[[-1,1]]),("pivots",[0,0]),
            ("negative_columns",[[ci(2)]])
        ]
        for k,v in mutations:
            d=copy.deepcopy(fixture());d[k]=v
            with self.subTest(k=k,v=v),self.assertRaises(ValueError):
                certify_complex_node(d)

if __name__=="__main__":
    unittest.main()
