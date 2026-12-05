#!/usr/bin/env python3
from fractions import Fraction as F
import random
import unittest

from check_b41_low_dimensional_sectors import certify, strict_copositive
from check_b41_box_vertex_positivity import certify as full
from check_b41_sign_product_vertices import certify as compressed


class SectorTests(unittest.TestCase):
    def test_scalar(self):
        r=certify([2,3],[[1],[-1]],[[[0,1],[0,1]]],eta=2)
        self.assertEqual(r["scalar_margin"],F(2))
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            certify([2,3],[[1],[-1]],[[[0,1],[0,1]]],eta=4)

    def test_interior_rejection(self):
        # Coordinate axes individually pass; the direction (1,1) fails.
        I=[[1,0],[0,1]]
        box=[[[F(3,4),F(3,4)],[F(3,4),F(3,4)]]]
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            certify([1,1],I,box)
        self.assertTrue(strict_copositive(F(1),F(-3,4),F(1)))
        self.assertFalse(strict_copositive(F(1),F(-1),F(1)))
        self.assertFalse(strict_copositive(F(1),F(-2),F(1)))

    def test_large_dense(self):
        n=m=12
        K=[[int(i%2==0),int(i%2==1)] for i in range(n)]
        box=[]
        for j in range(m):
            center=[F(0)]*n
            center[0]=F(1,10)
            center[1]=F(j-5,100)
            box.append([[a-F(1,100),a+F(1,100)] for a in center])
        r=certify([1]*n,K,box,eta=5)
        self.assertGreater(r["sectors"],2)
        self.assertLessEqual(r["sectors"],n+m+2)
        with self.assertRaisesRegex(ValueError,"vertex budget"):
            compressed([1]*n,K,box,eta=5)

    def test_degenerate_and_bad_inputs(self):
        self.assertEqual(certify([1,1],[[1,0],[0,1]],[])["sectors"],2)
        for args in [([1,1],[[1,0],[1,0]],[]),
                     ([1],[[0]],[]),([1],[[1]],[[[1,1]]]),
                     ([1],[[1]],[[[0.0,1]]]),([1],[[1]],[[[2,1]]])]:
            with self.assertRaises(ValueError):
                certify(*args)
        with self.assertRaises(ValueError):
            certify([1,1,1],[[1,0,0],[0,1,0],[0,0,1]],[])

    def test_differential(self):
        rng=random.Random(41720261205)
        counts=[0,0]
        def run(fn,d,K,box,eta):
            try:
                fn(d,K,box,eta=eta)
                return True
            except ValueError as exc:
                if "nonpositive" not in str(exc):
                    raise
                return False
        for _ in range(96):
            n,m=rng.randint(1,3),rng.randint(0,2)
            k=rng.randint(1,min(n,2))
            K=[[rng.randint(-2,2) for j in range(k)] for i in range(n)]
            d=[rng.randint(1,6) for i in range(n)]
            box=[]
            for j in range(m):
                col=[]
                for i in range(n):
                    c=F(rng.randint(-5,5),4)
                    r=F(rng.randint(0,2),4)
                    col.append([c-r,c+r])
                box.append(col)
            eta=F(rng.randint(0,2),4)
            expected=run(full,d,K,box,eta)
            self.assertEqual(run(certify,d,K,box,eta),expected)
            counts[int(expected)]+=1
        self.assertTrue(all(counts),counts)


if __name__=="__main__":
    unittest.main(verbosity=2)
