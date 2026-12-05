"""Exact rational B.41 compression witness for exterior quotient bounds."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random
import unittest
from check_b41_exterior_moment import add, mul, det_box, rat
from check_b41_exterior_quotient import quotient_certificate


def witness_certificate(d, lo, hi, b, W, tau=F(1)):
    """Return (certified, E, lower_leading_product); failure is inconclusive.

    W is an exact n-by-b real rational matrix in original D-coordinates.
    """
    if type(b) is not int or not 1 <= b <= 5:
        raise ValueError("witness order must be 1..5")
    old,E,L,_ = quotient_certificate(d,lo,hi,b,tau)
    n,m = len(d),len(lo[0])
    if len(W) != n or any(len(row) != b for row in W):
        raise ValueError("invalid witness shape")
    W = [list(map(rat,row)) for row in W]
    d,tau = list(map(rat,d)),rat(tau)
    gram = [[sum((W[i][j]*d[i]*W[i][k] for i in range(n)),F(0))
             for k in range(b)] for j in range(b)]
    den,_ = det_box([[(v,v) for v in row] for row in gram])
    if den <= 0:
        raise ValueError("witness must have full column rank")
    if b+1 > m:
        return True,E,L
    if comb(m,b)*b*(1 << (b-1)) > 200_000:
        return old,E,L
    a = [[(rat(x),rat(y)) for x,y in zip(l,h)] for l,h in zip(lo,hi)]
    c = []
    for j in range(b):
        row = []
        for k in range(m):
            z = (F(0),F(0))
            for i in range(n):
                z = add(z,mul((W[i][j],W[i][j]),a[i][k]))
            row.append(z)
        c.append(row)
    num = F(0)
    for J in combinations(range(m),b):
        l,h = det_box([[row[k] for k in J] for row in c])
        if l*h > 0:
            num += min(l*l,h*h)
    L = max(L,num/den)
    return old or E < tau*L,E,L


class Tests(unittest.TestCase):
    def test_delocalized_strict_improvement(self):
        s = [1,1,-1,-1]
        y = [[F(1,2)+F(3*i*j,16) for j in s] for i in s]
        tau = F(3,4)
        self.assertFalse(quotient_certificate([1]*4,y,y,1,tau)[0])
        self.assertEqual(witness_certificate([1]*4,y,y,1,[[1]]*4,tau),
                         (True,F(9,4),F(4)))
        self.assertEqual(witness_certificate([1]*4,y,y,1,[[2]]*4,tau),
                         (True,F(9,4),F(4)))

    def test_weighted_and_two_dimensional(self):
        y = [[10,0,0],[0,5,0],[0,0,F(1,4)]]
        self.assertEqual(witness_certificate([1]*3,y,y,2,[[1,1],[0,1],[0,0]],F(1,2)),
                         (True,F(625,4),F(2500)))
        z = [[2,0],[0,1]]
        self.assertEqual(witness_certificate([1,4],z,z,1,[[1],[0]],F(1,2)),
                         (True,F(1),F(4)))

    def test_invalid_witness(self):
        y = [[2,0],[0,1]]
        for W in ([[0],[0]],[[1]],[[1,0],[0,1]],[[1.0],[0]]):
            with self.assertRaises(ValueError):
                witness_certificate([1,1],y,y,1,W)

    def test_interval_vertices_independent(self):
        rng = Random(559)
        checked = 0
        for _ in range(100):
            lo = [[F(rng.randrange(-8,9),4) for j in range(2)] for i in range(2)]
            hi = [[x+F(rng.randrange(4),8) for x in row] for row in lo]
            d = [F(rng.randrange(1,5)),F(rng.randrange(1,5))]
            tau = F(rng.randrange(1,5),4)
            W = [[1],[rng.randrange(-3,4)]]
            ok,_,_ = witness_certificate(d,lo,hi,1,W,tau)
            if ok:
                for a,b,c,e in product(*[pair for l,h in zip(lo,hi) for pair in zip(l,h)]):
                    u = a*a+b*b-tau*d[0]
                    v = c*c+e*e-tau*d[1]
                    w = a*c+b*e
                    self.assertFalse(u >= 0 and v >= 0 and u*v-w*w >= 0)
                    checked += 1
        self.assertGreater(checked,0)


if __name__ == "__main__":
    unittest.main()
