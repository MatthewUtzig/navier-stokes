"""Exact rational-denominator index tests; no upstream data."""
from fractions import Fraction as F
from itertools import product
from random import Random
import unittest

from b41_rational_bernstein_index import SCHEMA, verify
from b41_adaptive_index_cover import inertia


def fixture(n,terms,q,b,threshold=0,depth=3,cells=256):
    return dict(schema=SCHEMA,dimension=n,
                terms=[[i,j,a,c,str(F(v))] for i,j,a,c,v in terms],
                denominator_terms=[[a,c,str(F(v))] for a,c,v in q],
                threshold=str(F(threshold)),max_nonpositive=b,
                max_depth=depth,max_cells=cells)


class TestRational(unittest.TestCase):
    def test_positive_denominator_needs_subdivision(self):
        terms=[(0,0,0,0,1),(1,1,0,0,-1)]
        q=[(0,0,F(5,16)),(1,0,-1),(2,0,1)]
        d=fixture(2,terms,q,1,depth=0)
        self.assertEqual(verify(d)["status"],"INCONCLUSIVE")
        d["max_depth"]=1
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertTrue(r["denominator_nonzero_verified"])
        self.assertEqual(r["positive_index_lower_bound"],1)
        d["max_cells"]=1
        self.assertFalse(verify(d)["denominator_nonzero_verified"])

    def test_negative_denominator_and_threshold(self):
        t=[(0,0,0,0,-2),(1,1,0,0,1)]
        q=[(0,0,-1),(1,0,-1)]
        self.assertEqual(verify(fixture(2,t,q,1,F(3,4)))["status"],"CERTIFIED")
        self.assertEqual(verify(fixture(2,t,q,1,1))["status"],"INCONCLUSIVE")

    def test_negative_denominator_flips_index(self):
        t=[(0,0,0,0,1),(1,1,0,0,1)]
        self.assertEqual(verify(fixture(2,t,[(0,0,-1)],0))["status"],"INCONCLUSIVE")
        t=[(0,0,0,0,-1),(1,1,0,0,-1)]
        self.assertEqual(verify(fixture(2,t,[(0,0,-1)],0))["status"],"CERTIFIED")

    def test_poles_even_when_formally_cancelled(self):
        q=[(0,0,F(1,9)),(1,0,F(-2,3)),(2,0,1)]
        t=[(0,0,a,b,c) for a,b,c in q]
        for depth in (0,2,4):
            r=verify(fixture(1,t,q,0,depth=depth))
            self.assertEqual(r["status"],"INCONCLUSIVE")
            self.assertFalse(r["denominator_nonzero_verified"])
        self.assertEqual(verify(fixture(1,[(0,0,0,0,1)],[],0))["status"],"INCONCLUSIVE")

    def test_exact_grid_regressions(self):
        rng=Random(4120)
        points=[F(0),F(1,3),F(1,2),F(1)]
        accepted=0
        for _ in range(60):
            sign=rng.choice([-1,1])
            q=[(0,0,sign*3),(1,0,sign),(0,1,sign)]
            n=3
            t=[(i,j,a,c,rng.randrange(-4,5)) for i in range(n)
               for j in range(i,n) for a,c in ((0,0),(1,0),(0,1))]
            th=F(rng.randrange(-3,4),2)
            b=rng.randrange(n)
            r=verify(fixture(n,t,q,b,th,depth=2))
            if r["status"]!="CERTIFIED":
                continue
            accepted+=1
            for x,y in product(points,repeat=2):
                den=sum(F(v)*x**a*y**c for a,c,v in q)
                m=[[F(0) for _ in range(n)] for _ in range(n)]
                for i,j,a,c,v in t:
                    m[i][j]+=F(v)*x**a*y**c/den
                    m[j][i]=m[i][j]
                for i in range(n):
                    m[i][i]-=th
                self.assertGreaterEqual(inertia(m)[0],r["positive_index_lower_bound"])
        self.assertGreater(accepted,0)

    def test_schema_rejections(self):
        t=[(0,0,0,0,1)]
        for q in ([(0,0,1),(0,0,2)],[(7,0,1)],[(True,0,1)]):
            with self.assertRaises(ValueError):
                verify(fixture(1,t,q,0))
        with self.assertRaises(ValueError):
            verify(fixture(4,t,[(4,0,1)],0))
        with self.assertRaises(ValueError):
            verify(fixture(1,t,[(0,0,1)],True))


if __name__=="__main__":
    unittest.main()
