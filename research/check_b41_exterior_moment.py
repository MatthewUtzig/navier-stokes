"""Bounded exact conditional B.41 exterior-moment certificate."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
import unittest

def rat(x):
    if type(x) not in (int, F):
        raise ValueError("expected int or Fraction")
    f = F(x)
    if max(f.numerator.bit_length(), f.denominator.bit_length()) > 256:
        raise ValueError("input rational too large")
    return f

def add(a, b):
    return a[0] + b[0], a[1] + b[1]

def mul(a, b):
    p = [x*y for x in a for y in b]
    return min(p), max(p)

def det_box(a):
    """Enclose determinant via signed subset expansion, no floats."""
    n = len(a)
    dp = {0: (F(1), F(1))}
    for i in range(n):
        nxt = {}
        for mask, v in dp.items():
            for j in range(n):
                if mask & (1 << j):
                    continue
                q = mul(v, a[i][j])
                if (mask >> (j+1)).bit_count() & 1:
                    q = (-q[1], -q[0])
                key = mask | (1 << j)
                nxt[key] = add(nxt.get(key, (F(0), F(0))), q)
        dp = nxt
    return dp[(1 << n)-1]

def certificate(d, lo, hi, b, tau=F(1)):
    """Return (certified, upper_e_r); False is inconclusive.

    Given H >= D-YY^T and lo<=Y<=hi, certify positive index >= n-b
    with a Y-dependent subspace and strict D-metric margin 1-tau.
    """
    n = len(d)
    if not 1 <= n <= 24 or type(b) is not int or not 0 <= b < n:
        raise ValueError("invalid dimensions or budget")
    if len(lo) != n or len(hi) != n:
        raise ValueError("invalid row count")
    m = len(lo[0])
    if m > 24 or any(len(row) != m for row in (*lo, *hi)):
        raise ValueError("invalid column count")
    d = [rat(x) for x in d]
    tau = rat(tau)
    if min(d) <= 0 or not 0 < tau <= 1:
        raise ValueError("invalid D or threshold")
    a = [[(rat(x), rat(y)) for x, y in zip(l, h)] for l,h in zip(lo,hi)]
    if any(x>y for row in a for x,y in row):
        raise ValueError("reversed interval")
    r = b+1
    if r > m:
        return True, F(0)
    if r > 6 or comb(n,r)*comb(m,r)*r*(1 << (r-1)) > 200_000:
        raise ValueError("reference work cap exceeded")
    upper = F(0)
    for rows in combinations(range(n), r):
        scale = F(1)
        for i in rows:
            scale *= d[i]
        for cols in combinations(range(m), r):
            l,h = det_box([[a[i][j] for j in cols] for i in rows])
            upper += max(l*l,h*h) / scale
    return upper < tau**r, upper

class Tests(unittest.TestCase):
    def test_large_nuisance_direction(self):
        lo = [[3,0],[0,F(1,5)]]
        hi = [[3,0],[0,F(1,4)]]
        self.assertEqual(certificate([1,1],lo,hi,1), (True,F(9,16)))
        self.assertEqual(certificate([1,1],lo,hi,1,F(4,5)), (True,F(9,16)))
    def test_strict_boundary(self):
        y = [[2,0],[0,F(1,2)]]
        self.assertEqual(certificate([1,1],y,y,1), (False,F(1)))
    def test_weighted(self):
        y = [[2,0],[0,2]]
        self.assertEqual(certificate([4,16],y,y,1), (True,F(1,4)))
    def test_rank_and_empty(self):
        self.assertEqual(certificate([1,1],[[100],[50]],[[100],[50]],1),(True,F(0)))
        self.assertEqual(certificate([1],[[]],[[]],0),(True,F(0)))
    def test_invalid(self):
        for args in [([1],[[0.0]],[[1]],0),([1],[[2]],[[1]],0),
                     ([0],[[0]],[[1]],0),([1],[[0]],[[1]],True),
                     ([1],[[0]],[[1]],0,0),([1],[[0]],[[1]],0,F(2))]:
            with self.assertRaises(ValueError):
                certificate(*args)
        with self.assertRaises(ValueError):
            certificate([1]*8,[[0]*8]*8,[[1]*8]*8,6)
    def test_exact_determinant_independent(self):
        from itertools import permutations
        from random import Random
        rng=Random(52103)
        for n in range(1,5):
            for _ in range(32):
                a=[[F(rng.randrange(-5,6),rng.randrange(1,5)) for j in range(n)] for i in range(n)]
                expected=F(0)
                for p in permutations(range(n)):
                    term=F((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
                    for i,j in enumerate(p): term*=a[i][j]
                    expected+=term
                self.assertEqual(det_box([[(x,x) for x in row] for row in a]),(expected,expected))
    def test_interval_vertices(self):
        from itertools import product
        from random import Random
        rng=Random(52104)
        for _ in range(64):
            l=[F(rng.randrange(-4,5),3) for j in range(4)]
            h=[x+F(rng.randrange(4),4) for x in l]
            lo=[l[:2],l[2:]]
            hi=[h[:2],h[2:]]
            d=[F(2),F(3)]
            _,u=certificate(d,lo,hi,1)
            for x in product(*zip(l,h)):
                self.assertLessEqual((x[0]*x[3]-x[1]*x[2])**2/6,u)

if __name__ == "__main__":
    unittest.main()
