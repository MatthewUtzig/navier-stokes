"""Deterministic sampled cross-check, not a continuum certificate."""
from fractions import Fraction as F
from random import Random
import unittest
from b41_polynomial_block_index import DEBT_SCHEMA, verify
from b41_adaptive_index_cover import inertia


class BlockInertiaCrosscheck(unittest.TestCase):
    def test_weighted_frame_lower_bounds_at_exact_points(self):
        rng=Random(20261205)
        accepted=points=0
        for trial in range(120):
            n=2*rng.randrange(2,5)
            tau=F(rng.randrange(-2,3),2)
            T=[]
            for i in range(n):
                T.append([i,i,0,0,str(tau+(F(8) if i%2==0 else -F(8)))])
                T.append([i,i,1,0,str(F(rng.randrange(-2,3),4))])
                for j in range(i+1,n):
                    T.append([i,j,0,0,str(F(rng.randrange(-3,4),4))])
                    T.append([i,j,0,1,str(F(rng.randrange(-3,4),4))])
            d=dict(schema=DEBT_SCHEMA,dimension=n,frame_dimension=n,form_terms=T,
                   frame_terms=[[i,i,0,0,"1"] for i in range(n)],threshold=str(tau),
                   blocks=[[2,1]]*(n//2),weights=[str(rng.randrange(1,4)) for i in range(n)],
                   max_depth=1,max_cells=16)
            out=verify(d)
            if out["status"]!="CERTIFIED":
                continue
            accepted+=1
            for x,y in ((F(0),F(0)),(F(0),F(1)),(F(1),F(0)),(F(1),F(1)),(F(2,7),F(3,11))):
                a=[[F(0) for j in range(n)] for i in range(n)]
                for i,j,p,q,c in T:
                    v=F(c)*x**p*y**q
                    a[i][j]+=v
                    if i!=j:
                        a[j][i]+=v
                for i in range(n):
                    a[i][i]-=tau
                self.assertGreaterEqual(inertia(a)[0],out["positive_index_lower_bound"],
                                        (trial,x,y))
                points+=1
        self.assertGreaterEqual(accepted,60,"cross-check must not pass vacuously")
        self.assertEqual(points,5*accepted)


if __name__=="__main__":
    unittest.main()
