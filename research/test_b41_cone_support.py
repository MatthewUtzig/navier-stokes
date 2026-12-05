#!/usr/bin/env python3
from fractions import Fraction as F
import random
import unittest

from check_b41_cone_support import certify, check_supports, Budget, split_cone, prune_rank_three
from check_b41_box_vertex_positivity import certify as full
from check_b41_sign_product_vertices import certify as compressed


class ConeSupportTests(unittest.TestCase):
    def test_three_dimensional_interior_failure(self):
        I=[[1,0,0],[0,1,0],[0,0,1]]
        box=[[[F(3,5),F(3,5)]]*3]
        # All principal 1x1 and 2x2 subspaces of I-C C^T pass.
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            certify([1,1,1],I,box)

    def test_singular_support_system(self):
        # Constant positive objective, singular higher-support KKT.
        self.assertEqual(check_supports([[F(1)]*3 for _ in range(3)],3,Budget()),7)
        # No nonpositive singleton, but zero on the pair midpoint.
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            check_supports([[F(1),F(-1)],[F(-1),F(1)]],2,Budget())

    def test_exact_split(self):
        rays=((F(1),F(0)),(F(0),F(1)))
        p,n=split_cone(rays,(F(1),F(-1)),Budget())
        mid=(F(1,2),F(1,2))
        self.assertEqual(set(p),{rays[0],mid})
        self.assertEqual(set(n),{rays[1],mid})

    def test_rank_three_hull_pruning(self):
        a,b,c=(F(1),F(0),F(0)),(F(0),F(-1),F(0)),(F(0),F(0),F(-1))
        ab=tuple((x+y)/2 for x,y in zip(a,b))
        center=tuple((x+y+z)/3 for x,y,z in zip(a,b,c))
        self.assertEqual(set(prune_rank_three({a,b,c,ab,center},Budget())),{a,b,c})
        self.assertEqual(set(prune_rank_three({a,b,ab},Budget())),{a,b})

    def test_large_dense_rank_three(self):
        n=m=9
        K=[[int(i%3==j) for j in range(3)] for i in range(n)]
        box=[]
        for j in range(m):
            center=[F(0)]*n
            center[0],center[1],center[2]=F(1,20),F(j-4,100),F(-1,20)
            box.append([[a-F(1,100),a+F(1,100)] for a in center])
        r=certify([1]*n,K,box,eta=2)
        self.assertGreater(r["cones"],4)
        with self.assertRaisesRegex(ValueError,"vertex budget"):
            compressed([1]*n,K,box,eta=2)

    def test_dependent_and_malformed(self):
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            certify([1,1,1],[[1,0,0],[1,0,0],[1,0,0]],[])
        for args in [([0],[[1]],[]),([1],[[1]],[[[0.0,1]]]),
                     ([1],[[1]],[[[1,0]]]),([1],[[True]],[])]:
            with self.assertRaises(ValueError):
                certify(*args)
        with self.assertRaises(ValueError):
            certify([1]*7,[[int(i==j) for j in range(7)] for i in range(7)],[])

    def test_differential(self):
        rng=random.Random(417031205)
        counts=[0,0]
        def run(fn,d,K,box,eta):
            try:
                fn(d,K,box,eta=eta)
                return True
            except ValueError as exc:
                if "nonpositive" not in str(exc):
                    raise
                return False
        for _ in range(100):
            n,m=rng.randint(1,3),rng.randint(0,2)
            k=rng.randint(1,n)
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
