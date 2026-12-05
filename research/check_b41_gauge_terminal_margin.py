#!/usr/bin/env python3
"""Exact quotient state-terminal reference, conditional on gauge independence."""
import unittest
from fractions import Fraction as F
from check_b41_terminal_margin import mat, tr, terminal_margin


def retained(a, gauge):
    if type(a) is not int or a < 0:
        raise ValueError("invalid slaved dimension")
    if any(type(i) is not int or not 0 <= i < a for i in gauge):
        raise ValueError("invalid gauge index")
    if len(set(gauge)) != len(gauge):
        raise ValueError("duplicate gauge index")
    E = set(gauge)
    return [i for i in range(a) if i not in E]


def exact_independence(H, a, gauge):
    """For an exact matrix, check symmetry and the specified zero rows/cols."""
    n = len(H)
    if not 0 <= a <= n:
        raise ValueError("invalid slaved dimension")
    retained(a, gauge)
    H = mat(H, n, n)
    return H == tr(H) and all(H[i][j] == 0 and H[j][i] == 0
                              for i in gauge for j in range(n))


def gauge_terminal_margin(L, N, M, gauge):
    a = len(L)
    if a < 1:
        raise ValueError("reference requires nonempty original slaved coordinates")
    b = len(L[0])
    I = retained(a, gauge)
    k = len(I)
    L, N, M = mat(L, a, b), mat(N, a+b, k), mat(M, k, k)
    if k == 0:
        return {"retained": [], "slaved_margin": [], "pivots": [],
                "coordinate_map": []}
    Lp = [L[i] for i in I]
    Np = [N[i] for i in I + list(range(a, a+b))]
    return {"retained": I, **terminal_margin(Lp, Np, M)}


class GaugeTests(unittest.TestCase):
    def test_discarded_coordinate(self):
        o = gauge_terminal_margin([["1/2"], [9]], [[2],[100],[1]],
                                  [["3/4"]], [1])
        self.assertEqual(o["retained"], [0])
        self.assertEqual(o["slaved_margin"], [[F(1,3)]])

    def test_empty_gauge(self):
        L,N,M = [[0]], [[2],[1]], [[4]]
        o = gauge_terminal_margin(L,N,M,[])
        self.assertEqual(o["slaved_margin"],
                         terminal_margin(L,N,M)["slaved_margin"])

    def test_full_gauge(self):
        self.assertEqual(gauge_terminal_margin([[1],[2]], [[],[],[]],
                                               [], [0,1])["slaved_margin"], [])
        with self.assertRaises(ValueError):
            gauge_terminal_margin([[1]], [[1],[0]], [[1]], [0])

    def test_exact_independence(self):
        self.assertTrue(exact_independence([[1,0,2],[0,0,0],[2,0,4]],2,[1]))
        self.assertFalse(exact_independence([[1,1,2],[1,0,0],[2,0,4]],2,[1]))
        self.assertFalse(exact_independence([[1,0],[1,0]],2,[1]))

    def test_singular_quotient_map(self):
        with self.assertRaises(ValueError):
            gauge_terminal_margin([[2],[5]], [[2],[99],[1]], [[1]], [1])

    def test_bad_gauge(self):
        for E in [[-1],[2],[0,0],[True]]:
            with self.subTest(E=E), self.assertRaises(ValueError):
                gauge_terminal_margin([[0],[0]], [[1],[0],[0]], [[1]], E)


if __name__ == "__main__":
    unittest.main(verbosity=2)
