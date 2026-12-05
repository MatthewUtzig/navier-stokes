"""Exact congruence and interval regressions for weighted Gram inertia."""
from fractions import Fraction as F
from itertools import product
from random import Random
import unittest
from b41_weighted_gram_inertia import certify_weighted
from b41_interval_schur_inertia import certify
from test_b41_descartes_index import inertia, point


def bad_index(d, Z, w, tau):
    n = len(d)
    A = [[(tau*d[i] if i == j else F(0)) -
          sum((w[k]*Z[i][k]*Z[j][k] for k in range(len(w))), F(0))
          for j in range(n)] for i in range(n)]
    _, q, z = inertia(A)
    return q+z


class WeightedTests(unittest.TestCase):
    def test_non_square_strict_gain(self):
        Z = [[F(3,5),F(0)],[F(0),F(1)]]
        r = certify_weighted([1,1], point(Z), [(2,2),(9,9)], 1, F(3,4))
        self.assertTrue(r["pass"])
        self.assertEqual(r["bad_index_upper"], 1)
        # A naive sqrt(2) <= 3/2 inflation loses the first direction.
        inflated = [[F(9,10),F(0)],[F(0),F(3)]]
        self.assertFalse(certify([1,1], point(inflated), 1, F(3,4))["pass"])

    def test_threshold_equality(self):
        r = certify_weighted([1], point([[F(1,2)]]), [(4,4)], 0, 1)
        self.assertFalse(r["pass"])
        self.assertEqual(r["bad_index_upper"], 1)

    def test_zero_and_empty(self):
        r = certify_weighted([1,2], point([[99],[99]]), [(0,0)], 0, 1)
        self.assertTrue(r["pass"])
        self.assertEqual(r["active_columns"], [])
        self.assertEqual(r["bad_index_upper"], 0)
        self.assertTrue(certify_weighted([1,2], [[],[]], [], 0, 1)["pass"])

    def test_exact_rectangular(self):
        rng = Random(578)
        for n,m in [(1,5),(2,3),(4,2),(3,3),(5,1)]:
            for _ in range(24):
                d = [F(rng.randint(1,5),2) for i in range(n)]
                Z = [[F(rng.randint(-4,4),3) for j in range(m)] for i in range(n)]
                w = [F(rng.randint(0,8),3) for j in range(m)]
                tau = F(rng.randint(1,4),4)
                r = certify_weighted(d, point(Z), [(x,x) for x in w], 0, tau)
                self.assertEqual(r["bad_index_upper"], bad_index(d,Z,w,tau))

    def test_interval_corners_and_center(self):
        rng = Random(579)
        for _ in range(16):
            n,m = 2,2
            d = [F(1),F(2)]
            Z = [[None]*m for i in range(n)]
            for i in range(n):
                for j in range(m):
                    a = F(rng.randint(-3,3),2)
                    Z[i][j] = (a,a+F(1,4))
            w = [(F(0),F(2)),(F(1,3),F(4,3))]
            tau = F(3,4)
            r = certify_weighted(d,Z,w,0,tau)
            for v in product(*(a for row in Z for a in row), *w):
                self.assertLessEqual(bad_index(d,[v[:2],v[2:4]],v[4:],tau),
                                     r["bad_index_upper"])
            mid = [[sum(a)/2 for a in row] for row in Z]
            self.assertLessEqual(bad_index(d,mid,[sum(a)/2 for a in w],tau),
                                 r["bad_index_upper"])

    def test_reject_invalid(self):
        for w in [[],[(-1,2)],[(2,1)],[(1,0.5)],[(1,)],[(True,True)]]:
            with self.assertRaises((ValueError, TypeError)):
                certify_weighted([1], [[(1,1)]], w,0,1)
        with self.assertRaises(ValueError):
            certify_weighted([1], [[(2,1)]], [(0,0)],0,1)
        with self.assertRaises(ValueError):
            certify_weighted([1], [[(1,1)]], [(0,0)],0,0)

if __name__ == "__main__":
    unittest.main()
