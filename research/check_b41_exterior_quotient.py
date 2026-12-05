"""B.41 exterior quotient: conditional exact-rational index certificate."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random
import unittest
from check_b41_exterior_moment import certificate, det_box, rat


def quotient_certificate(d, lo, hi, b, tau=F(1)):
    """Return (certified, E, L, S); rejection is inconclusive."""
    old, E = certificate(d, lo, hi, b, tau)
    n, m, r = len(d), len(lo[0]), b+1
    if r > m:
        return True, E, F(0), F(0)  # rank receipt
    if b == 0:
        return old, E, F(1), F(1)
    if comb(n,b)*comb(m,b)*b*(1 << (b-1)) > 200_000:
        return old, E, F(0), F(0)  # bounded optional improvement
    d, tau = list(map(rat,d)), rat(tau)
    a = [[(rat(x),rat(y)) for x,y in zip(l,h)] for l,h in zip(lo,hi)]
    rows, cols = {}, {}
    for I in combinations(range(n),b):
        scale = F(1)
        for i in I:
            scale *= d[i]
        for J in combinations(range(m),b):
            l,h = det_box([[a[i][j] for j in J] for i in I])
            lower = min(l*l,h*h)/scale if l*h > 0 else F(0)
            rows[I] = rows.get(I,F(0)) + lower
            cols[J] = cols.get(J,F(0)) + lower
    L = max([F(0), *rows.values(), *cols.values()])
    S = sum(rows.values(), F(0))
    return old or E < tau*L or r*E < tau*S, E, L, S


class Tests(unittest.TestCase):
    def test_strict_improvement(self):
        lo = [[100,0],[0,F(1,4)]]
        hi = [[100,0],[0,F(1,2)]]
        self.assertFalse(certificate([1,1],lo,hi,1,F(1,2))[0])
        self.assertEqual(quotient_certificate([1,1],lo,hi,1,F(1,2)),
                         (True,F(2500),F(10000),F(160001,16)))

    def test_boundary(self):
        y = [[100,0],[0,1]]
        self.assertFalse(quotient_certificate([1,1],y,y,1)[0])

    def test_rank_and_zero_budget(self):
        self.assertTrue(quotient_certificate([1,1],[[100],[50]],[[100],[50]],1)[0])
        self.assertTrue(quotient_certificate([1],[[F(1,2)]],[[F(1,2)]],0)[0])
        self.assertFalse(quotient_certificate([1],[[1]],[[1]],0)[0])

    def test_aggregate_only(self):
        # Singular squares 4 and 4/9, delocalized in both bases.
        s = [1,1,-1,-1]
        y = [[F(1,2)+F(i*j,6) for j in s] for i in s]
        ok,E,L,S = quotient_certificate([1]*4,y,y,1)
        self.assertTrue(ok)
        self.assertEqual((E,L,S),(F(16,9),F(10,9),F(40,9)))
        self.assertGreaterEqual(E,1)
        self.assertGreaterEqual(E,L)
        self.assertLess(2*E,S)

    def test_independent_psd_vertices(self):
        rng = Random(20261205)
        count = accepted = 0
        for _ in range(250):
            lo = [[F(rng.randrange(-12,13),4) for j in range(2)] for i in range(2)]
            hi = [[x+F(rng.randrange(0,4),8) for x in row] for row in lo]
            d = [F(rng.randrange(1,5)),F(rng.randrange(1,5))]
            tau = F(rng.randrange(1,5),4)
            ok,_,_,_ = quotient_certificate(d,lo,hi,1,tau)
            if ok:
                accepted += 1
                for a,b,c,e in product(*[pair for l,h in zip(lo,hi) for pair in zip(l,h)]):
                    u = a*a+b*b-tau*d[0]
                    v = c*c+e*e-tau*d[1]
                    w = a*c+b*e
                    self.assertFalse(u >= 0 and v >= 0 and u*v-w*w >= 0)
                    count += 1
        self.assertEqual((accepted,count),(112,1792))


if __name__ == "__main__":
    unittest.main()
