#!/usr/bin/env python3
"""Exact reference gate for a conditional robust B.41 subspace bound."""
from fractions import Fraction as F
import unittest


def rational(x):
    if isinstance(x, bool) or not isinstance(x, (int, str, F)):
        raise ValueError("exact rationals required")
    return F(x)


def matrix(x, rows, cols):
    if len(x) != rows or any(len(row) != cols for row in x):
        raise ValueError("invalid matrix dimensions")
    return [[rational(v) for v in row] for row in x]


def certify(d, b, u, v, c, r, w):
    """Check a sufficient inequality; false means inconclusive, not disproof."""
    d = list(map(rational, d))
    n = len(d)
    if not n or any(x <= 0 for x in d):
        raise ValueError("positive diagonal lower bounds required")
    if type(b) is not int or not 0 <= b <= n:
        raise ValueError("invalid codimension budget")
    if len(u) != n:
        raise ValueError("invalid basis rows")
    k = len(u[0])
    if k > b:
        raise ValueError("factor exceeds codimension budget")
    w = list(map(rational, w))
    m = len(w)
    if any(x <= 0 for x in w):
        raise ValueError("strictly positive Schur weights required")
    u, v = matrix(u, n, k), matrix(v, k, m)
    c, r = matrix(c, n, m), matrix(r, n, m)
    if any(x < 0 for row in r for x in row):
        raise ValueError("negative interval radius")
    R = [[abs(c[i][j] - sum(u[i][l]*v[l][j] for l in range(k)))
          + r[i][j] for j in range(m)] for i in range(n)]
    # Matrix-free G w = R^T D^{-1} R w.
    h = [sum(R[i][j]*w[j] for j in range(m))/d[i] for i in range(n)]
    rho = max((sum(R[i][j]*h[i] for i in range(n))/w[j]
               for j in range(m)), default=F(0))
    trace = sum((R[i][j]**2/d[i] for i in range(n) for j in range(m)), F(0))
    return {"accepted": rho < 1, "rho": rho, "trace": trace,
            "dimension_lower_if_accepted": n-k,
            "euclidean_floor_if_accepted": (1-rho)*min(d) if rho < 1 else None}


class RobustPenaltyTests(unittest.TestCase):
    def test_full_rank_interval_and_trace_failure(self):
        z = certify([1,1,1], 1, [[1],[0],[0]], [[2,0,0]],
                    [[2,0,0],[0,"3/4",0],[0,0,"3/4"]],
                    [[0,0,0],[0,"1/16",0],[0,0,"1/16"]], [1,1,1])
        self.assertTrue(z["accepted"])
        self.assertEqual(z["rho"], F(169,256))
        self.assertEqual(z["trace"], F(169,128))
        self.assertEqual(z["euclidean_floor_if_accepted"], F(87,256))
        self.assertEqual(z["dimension_lower_if_accepted"], 2)

    def test_strict_boundary(self):
        z = certify([1,1], 1, [[1],[0]], [[2,0]], [[2,0],[0,1]],
                    [[0,0],[0,0]], [1,1])
        self.assertFalse(z["accepted"])
        self.assertEqual(z["rho"], 1)
        self.assertIsNone(z["euclidean_floor_if_accepted"])

    def test_exact_factor(self):
        z = certify([2,3], 1, [[1],[2]], [[3,4]], [[3,4],[6,8]],
                    [[0,0],[0,0]], [1,1])
        self.assertEqual(z["rho"], 0)
        self.assertEqual(z["euclidean_floor_if_accepted"], 2)

    def test_zero_columns(self):
        z = certify([2,3], 0, [[],[]], [], [[],[]], [[],[]], [])
        self.assertTrue(z["accepted"])
        self.assertEqual(z["dimension_lower_if_accepted"], 2)

    def test_weighted_schur(self):
        # G=[[1/4,1/2],[1/2,1]] is not contractive; scaling by 1/2
        # gives G=[[1/16,1/8],[1/8,1/4]], weighted rho=5/16.
        z = certify([1], 0, [[]], [], [["1/4","1/2"]], [[0,0]], [1,2])
        self.assertEqual(z["rho"], F(5,16))
        self.assertTrue(z["accepted"])

    def test_bad_inputs(self):
        base = ([1], 0, [[]], [], [[0]], [[0]], [1])
        for index, value in [(0,[0]), (0,[1.0]), (1,-1),
                             (2,[[1]]), (4,[[0,0]]), (5,[[-1]]), (6,[0])]:
            args = list(base)
            args[index] = value
            with self.subTest(index=index, value=value):
                with self.assertRaises(ValueError):
                    certify(*args)


if __name__ == "__main__":
    unittest.main(verbosity=2)
