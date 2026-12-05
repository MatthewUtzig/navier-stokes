"""Signed midpoint/radius LDL certificate for the B.41 residual Gram."""
from fractions import Fraction as F
from itertools import product, permutations
from random import Random
import unittest

from check_b41_exterior_moment import rat
from check_b41_selected_column_gram import certify, enclose_gram, checked_weights


def bounded(x):
    if max(x.numerator.bit_length(), x.denominator.bit_length()) > 16384:
        raise ValueError("LDL arithmetic bit cap exceeded")
    return x


def positive_ldl(matrix):
    """Exact symmetric Schur/LDL pivots; diagnostic is not an eigenvalue."""
    a = [[bounded(F(x)) for x in row] for row in matrix]
    n = len(a)
    min_p = None
    for k in range(n):
        p = a[k][k]
        min_p = p if min_p is None else min(min_p, p)
        if p <= 0:
            return False, min_p
        for i in range(k+1,n):
            for j in range(i,n):
                a[i][j] = bounded(a[i][j] - a[i][k]*a[j][k]/p)
                a[j][i] = a[i][j]
    return True, min_p


def signed_margin_matrix(d, lo, hi, selected, tau=F(1), weights=None):
    """Return (g_lower, exact signed midpoint-radius margin matrix).

    (None, []) is the immediate rank case; (0, None) is an
    inconclusive anchor. No positive-definiteness assertion is made.
    """
    selected = tuple(selected)
    tau = rat(tau)
    if not 0 < tau <= 1:
        raise ValueError("invalid threshold")
    g, m = enclose_gram(d,lo,hi,selected)
    q = len(lo[0])-len(selected)
    w = checked_weights(q,weights)
    if g is None:
        return None, []
    if m is None:
        return g, None
    c = [[(l+h)/2 for l,h in row] for row in m]
    r = [[(h-l)/2 for l,h in row] for row in m]
    delta = [sum(r[i][j]*w[j]/w[i] for j in range(q)) for i in range(q)]
    s = [[-c[i][j] + (tau*g-delta[i] if i==j else F(0))
          for j in range(q)] for i in range(q)]
    return g, s


def certify_signed(d, lo, hi, selected, tau=F(1), weights=None):
    """Return (certified, g_lower, smallest encountered LDL pivot)."""
    g, s = signed_margin_matrix(d, lo, hi, selected, tau, weights)
    if g is None:
        return True, None, None
    if s is None:
        return False, g, None
    ok, pivot = positive_ldl(s)
    return ok, g, pivot


def point_case():
    return [[1,0,0,0],
            [0,F(1,2),0,F(-1,2)],
            [0,F(-1,2),F(1,2),0],
            [0,0,F(-1,2),F(1,2)]]


def determinant_direct(a):
    n = len(a)
    z = F(0)
    for p in permutations(range(n)):
        v = F((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
        for i,j in enumerate(p):
            v *= a[i][j]
        z += v
    return z


class Tests(unittest.TestCase):
    def test_signed_cancellation_strict_improvement(self):
        y = point_case()
        self.assertEqual(certify([1]*4,y,y,[0]),(False,F(1),F(1)))
        self.assertEqual(certify_signed([1]*4,y,y,[0]),
                         (True,F(1),F(1,3)))

    def test_narrow_interval_signed_cancellation(self):
        lo = point_case()
        hi = [row[:] for row in lo]
        hi[1][1] += F(1,100)
        self.assertFalse(certify([1]*4,lo,hi,[0])[0])
        self.assertTrue(certify_signed([1]*4,lo,hi,[0])[0])

    def test_strict_boundary_and_singular(self):
        y = [[1,0],[0,1]]
        self.assertEqual(certify_signed([1,1],y,y,[0]),(False,F(1),F(0)))
        y = [[0,0],[0,1]]
        self.assertEqual(certify_signed([1,1],y,y,[0]),(False,F(0),None))

    def test_rank_and_zero_budget(self):
        self.assertEqual(certify_signed([1,1],[[10],[10]],[[10],[10]],[0]),
                         (True,None,None))
        self.assertEqual(certify_signed([1],[[F(1,2)]],[[F(1,2)]],[]),
                         (True,F(1),F(3,4)))

    def test_nonorthogonal_anchors_and_weighted_metric(self):
        y = [[2,1,1],[1,2,2],[0,0,F(1,2)]]
        self.assertEqual(certify_signed([1,1,1],y,y,[0,1]),
                         (True,F(9),F(27,4)))
        y = [[2,0,0],[0,3,0],[0,0,3]]
        self.assertTrue(certify_signed([4,25,16],y,y,[0],1,[2,3])[0])

    def test_invalid_inputs(self):
        y = [[1,0],[0,1]]
        for args in [([1,1],y,y,[True]),([1,1],y,y,[0],2),
                     ([1,1],y,y,[0],1,[0]),([0,1],y,y,[0])]:
            with self.assertRaises(ValueError):
                certify_signed(*args)

    def test_exact_dominance_and_independent_psd_vertices(self):
        rng = Random(21021205)
        accepted = 0
        d = [F(1),F(2),F(3),F(4)]
        w = [F(1),F(2),F(3)]
        for _ in range(64):
            lo = [[F(i==0) if j==0 else F(rng.randrange(-4,5),8)
                   for j in range(4)] for i in range(4)]
            hi = [row[:] for row in lo]
            hi[1][1] += F(1,20)
            hi[2][2] += F(1,20)
            old = certify(d,lo,hi,[0],1,w)[0]
            ok,g,pivot = certify_signed(d,lo,hi,[0],1,w)
            if old:
                self.assertTrue(ok)
            if not ok:
                continue
            accepted += 1
            for a,b in product((lo[1][1],hi[1][1]),(lo[2][2],hi[2][2])):
                y = [row[:] for row in lo]
                y[1][1],y[2][2] = a,b
                def dot(i,j):
                    return sum(y[l][i]*y[l][j]/d[l] for l in range(4))
                actual_g = dot(0,0)
                s = [[actual_g*F(i==j) -
                       (actual_g*dot(i+1,j+1)-dot(0,i+1)*dot(0,j+1))
                       for j in range(3)] for i in range(3)]
                for k in range(1,4):
                    self.assertGreater(determinant_direct([row[:k] for row in s[:k]]),0)
        self.assertGreaterEqual(accepted, 32)
        print("accepted interval boxes:", accepted,
              "independent PSD vertices:", 4*accepted)


if __name__ == "__main__":
    unittest.main()
