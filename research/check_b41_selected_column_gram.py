"""Conditional B.41 selected-column exterior-Gram certificate, exact rationals."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from random import Random
import unittest

from check_b41_exterior_moment import rat, det_box, add, mul


def square_bounds(z):
    l, h = z
    return (F(0) if l <= 0 <= h else min(l*l, h*h), max(l*l, h*h))


def enclose_gram(d, lo, hi, selected):
    """Return (g_lower, interval_M) using bounded exact minors.

    (None, []) denotes immediate rank; (0, None) is an inconclusive
    anchor. Otherwise interval_M is a symmetric enclosure.
    """
    n = len(d)
    if not 1 <= n <= 24 or len(lo) != n or len(hi) != n:
        raise ValueError("invalid row dimension")
    m = len(lo[0])
    if m > 24 or any(len(row) != m for row in (*lo, *hi)):
        raise ValueError("invalid column dimension")
    j = tuple(selected)
    b = len(j)
    if b >= n or any(type(i) is not int or not 0 <= i < m for i in j):
        raise ValueError("invalid selected columns")
    if len(set(j)) != b:
        raise ValueError("duplicate selected column")
    d = [rat(x) for x in d]
    if min(d) <= 0:
        raise ValueError("invalid metric")
    a = [[(rat(x), rat(y)) for x, y in zip(l, h)] for l, h in zip(lo, hi)]
    if any(l > h for row in a for l, h in row):
        raise ValueError("reversed interval")
    k = tuple(i for i in range(m) if i not in j)
    q = len(k)
    if q == 0:
        return None, []
    r = b+1
    if r > 6:
        raise ValueError("reference minor order cap exceeded")
    cost = (comb(n,b)*max(1,b*(1 << max(0,b-1)))
            + comb(n,r)*(q*r*(1 << (r-1)) + q*(q+1)//2))
    if cost > 200_000:
        raise ValueError("reference work cap exceeded")

    def minor(rows, cols):
        return det_box([[a[i][c] for c in cols] for i in rows])

    gl = F(0)
    for rows in combinations(range(n), b):
        gl += square_bounds(minor(rows, j))[0] / prod(d[i] for i in rows)
    if gl <= 0:
        return gl, None

    M = [[(F(0), F(0)) for _ in k] for _ in k]
    for rows in combinations(range(n), r):
        scale = prod(d[i] for i in rows)
        v = [minor(rows, j+(c,)) for c in k]
        for i in range(q):
            for l in range(i, q):
                z = square_bounds(v[i]) if i == l else mul(v[i], v[l])
                M[i][l] = add(M[i][l], (z[0]/scale, z[1]/scale))
                M[l][i] = M[i][l]
    return gl, M


def checked_weights(q, weights):
    w = [F(1)]*q if weights is None else [rat(x) for x in weights]
    if len(w) != q or any(x <= 0 for x in w):
        raise ValueError("invalid Gershgorin weights")
    return w


def certify(d, lo, hi, selected, tau=F(1), weights=None):
    """Return (certified, anchor_gram_lower, residual_gram_row_upper).

    Given H >= D-YY^T, success certifies a Y-dependent positive
    subspace of dimension n-len(selected) with D-margin 1-tau.
    None as anchor bound denotes the rank case; failure is inconclusive.
    """
    selected = tuple(selected)
    tau = rat(tau)
    if not 0 < tau <= 1:
        raise ValueError("invalid threshold")
    gl, M = enclose_gram(d, lo, hi, selected)
    q = len(lo[0]) - len(selected)
    w = checked_weights(q, weights)
    if gl is None:
        return True, None, F(0)
    if M is None:
        return False, gl, None
    upper = max(M[i][i][1] + sum(
        max(abs(M[i][l][0]), abs(M[i][l][1]))*w[l]/w[i]
        for l in range(q) if l != i) for i in range(q))
    return upper < tau*gl, gl, upper


class Tests(unittest.TestCase):
    def test_strict_improvement(self):
        y = [[1,0,0],[0,F(4,5),0],[0,0,F(4,5)]]
        self.assertEqual(certify([1,1,1],y,y,[0]), (True,F(1),F(16,25)))
        e = 2*F(16,25)+F(16,25)**2
        self.assertGreaterEqual(e, 1)
        self.assertGreaterEqual(2*e, 1+2*F(16,25))

    def test_interval_and_weighted_metric(self):
        lo = [[2,0,0],[0,2,0],[0,0,2]]
        hi = [[2,0,0],[0,3,0],[0,0,3]]
        self.assertEqual(certify([4,25,16],lo,hi,[0]), (True,F(1),F(9,16)))

    def test_weighted_gershgorin(self):
        y = [[1,0,0],[0,F(1,2),F(3,4)]]
        self.assertEqual(certify([1,1],y,y,[0],F(7,8)),
                         (False,F(1),F(15,16)))
        self.assertEqual(certify([1,1],y,y,[0],F(7,8),[2,3]),
                         (True,F(1),F(13,16)))

    def test_strict_boundary_and_singular(self):
        y = [[1,0],[0,1]]
        self.assertEqual(certify([1,1],y,y,[0]), (False,F(1),F(1)))
        y = [[0,0],[0,1]]
        self.assertEqual(certify([1,1],y,y,[0]), (False,F(0),None))

    def test_rank_and_zero_budget(self):
        self.assertEqual(certify([1,1],[[10],[10]],[[10],[10]],[0]),
                         (True,None,F(0)))
        self.assertEqual(certify([1],[[F(1,2)]],[[F(1,2)]],[]),
                         (True,F(1),F(1,4)))

    def test_nonorthogonal_two_anchor_columns(self):
        y = [[2,1,1],[1,2,2],[0,0,F(1,2)]]
        self.assertEqual(certify([1,1,1],y,y,[0,1]), (True,F(9),F(9,4)))

    def test_invalid(self):
        y = [[1,0],[0,1]]
        for args in [([0,1],y,y,[0]),([1,1],y,y,[True]),
                     ([1,1],y,y,[0,0]),([1,1],y,y,[2]),
                     ([1,1],y,y,[0],F(0)),([1,1],y,y,[0],1,[0])]:
            with self.assertRaises(ValueError):
                certify(*args)

    def test_independent_projected_gram_vertices(self):
        rng = Random(20561205)
        d = [F(2),F(3),F(5)]
        for _ in range(32):
            lo = [[F(3), F(rng.randrange(-3,4),4), F(rng.randrange(-3,4),4)],
                  [F(1), F(rng.randrange(-3,4),4), F(rng.randrange(-3,4),4)],
                  [F(0), F(rng.randrange(-3,4),4), F(rng.randrange(-3,4),4)]]
            hi = [row[:] for row in lo]
            hi[1][1] += F(1,5)
            hi[2][2] += F(1,7)
            ok, gl, u = certify(d,lo,hi,[0],F(1),[2,3])
            for a,b in product((lo[1][1],hi[1][1]),(lo[2][2],hi[2][2])):
                y = [row[:] for row in lo]
                y[1][1], y[2][2] = a,b
                def dot(i,j):
                    return sum(y[l][i]*y[l][j]/d[l] for l in range(3))
                g = dot(0,0)
                p11 = g*dot(1,1)-dot(0,1)**2
                p22 = g*dot(2,2)-dot(0,2)**2
                p12 = g*dot(1,2)-dot(0,1)*dot(0,2)
                self.assertLessEqual(gl,g)
                self.assertLessEqual(max(p11+F(3,2)*abs(p12),
                                         p22+F(2,3)*abs(p12)),u)
                if ok:
                    self.assertGreater(g-p11,0)
                    self.assertGreater((g-p11)*(g-p22)-p12*p12,0)


if __name__ == "__main__":
    unittest.main()
