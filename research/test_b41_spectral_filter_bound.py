"""Independent exact polynomial trace checks and negative regressions."""
import itertools
import random
import unittest
from fractions import Fraction as F
from b41_spectral_moment_bound import certify
from b41_spectral_filter_bound import certify_filtered


def diagonal_box(centers,radii):
    return [[(c-r,c+r) if i==j else (0,0)
             for j in range(len(centers))]
            for i,(c,r) in enumerate(zip(centers,radii))]


def independent_filter_trace(d,y,roots):
    # Evaluate the expanded polynomial via exact closed walks.
    m=len(y[0])
    g=[[sum((row[j]*row[k]/di for row,di in zip(y,d)),F(0))
        for k in range(m)] for j in range(m)]
    coeff=[F(0),F(1)]
    for r in roots:
        for _ in range(2):
            nxt=[F(0)]*(len(coeff)+1)
            for j,c in enumerate(coeff):
                nxt[j]-=r*c
                nxt[j+1]+=c
            coeff=nxt
    total=F(0)
    for p,c in enumerate(coeff):
        if not c:
            continue
        moment=F(0)
        for cycle in itertools.product(range(m),repeat=p):
            term=F(1)
            for j in range(p):
                term*=g[cycle[j]][cycle[(j+1)%p]]
            moment+=term
        total+=c*moment
    return total


class FilterTests(unittest.TestCase):
    def test_clustered_spectrum(self):
        box=diagonal_box([F(1009,1000)]+[F(949,1000)]*7,[F(1,1000)]*8)
        for p in range(1,9):
            self.assertFalse(certify([1]*8,box,1,p,"1/100")["pass"])
        r=certify_filtered([1]*8,box,1,["9/10"],"1/100")
        self.assertTrue(r["pass"])
        self.assertEqual(r["upper"], F(101,100)**2*(F(101,100)**2-F(9,10))**2
                         +7*F(19,20)**2*(F(19,20)**2-F(9,10))**2)
        self.assertEqual(r["threshold"],2*F(99,100)*F(9,100)**2)

    def test_equality(self):
        box=diagonal_box([F(1,2),F(1,2),F(0)],[F(0)]*3)
        for roots in ([F(1,8)],[F(1,8),F(1,16)],[F(0)]):
            r=certify_filtered([1]*3,box,1,roots,"3/4")
            self.assertEqual(r["upper"],r["threshold"])
            self.assertFalse(r["pass"])

    def test_independent_samples(self):
        rng=random.Random(20261206)
        for _ in range(12):
            d=[F(rng.randint(1,3)) for _ in range(2)]
            box=[]
            for i in range(2):
                row=[]
                for j in range(2):
                    c,r=F(rng.randint(-5,5),4),F(rng.randint(0,2),4)
                    row.append((c-r,c+r))
                box.append(row)
            for roots in ([F(1,4)],[F(1,4),F(1,2)]):
                bound=certify_filtered(d,box,1,roots,"1/8")["upper"]
                for signs in itertools.product((0,1),repeat=4):
                    y=[[box[i][j][signs[2*i+j]] for j in range(2)] for i in range(2)]
                    value=independent_filter_trace(d,y,roots)
                    self.assertGreaterEqual(value,0)
                    self.assertLessEqual(value,bound)
                y=[[sum(pair)/2 for pair in row] for row in box]
                self.assertLessEqual(independent_filter_trace(d,y,roots),bound)

    def test_empty(self):
        self.assertTrue(certify_filtered([1,2],[[],[]],0,[0],"1/2")["pass"])

    def test_bad_inputs(self):
        for roots in ([],[F(1,2)],[-1],[0.1],[0]*5):
            with self.assertRaises(ValueError):
                certify_filtered([1],[[(0,1)]],0,roots,"1/2")
        with self.assertRaises(ValueError):
            certify_filtered([1],[[(1,0)]],0,[0],"1/2")
        with self.assertRaises(ValueError):
            certify_filtered([1],[[(0,1)]*200],0,[0]*4,"1/2")


if __name__=="__main__":
    unittest.main()
