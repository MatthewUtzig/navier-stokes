"""Exact synthetic regressions; not authentic Appendix B evidence."""
from fractions import Fraction as F
from itertools import product
import random
import unittest

import b41_adaptive_index_cover as old
from b41_lifted_index_bound import certify, verify_cover, lifted_lower_matrix


def exact_form(d, y, tau):
    n, m = len(d), len(y[0])
    return [[(tau*d[i] if i == k else F(0)) -
             sum((y[i][j]*y[k][j] for j in range(m)), F(0))
             for k in range(n)] for i in range(n)]


class LiftedIndexTests(unittest.TestCase):
    def test_strict_one_leaf_separation(self):
        d = [1, 1]
        y = [[(-F(1, 4), F(1, 4)), (F(1, 4), F(1, 4))],
             [(4, 4), (0, 0)]]
        nd, ny, tau, _ = old.normalize(d, y, 1, 1)
        self.assertEqual(old.lower_matrix(nd, ny, tau),
                         [[-F(1, 8), 0], [0, -16]])
        self.assertEqual(lifted_lower_matrix(nd, ny, tau),
                         [[F(5, 8), 0], [0, -19]])
        self.assertEqual(old.certify(d, y, 1, 1, max_nodes=1)["status"],
                         "INCONCLUSIVE")
        r = certify(d, y, 1, 1, max_nodes=1)
        self.assertEqual(r["status"], "CERTIFIED")
        self.assertEqual(r["nodes"], 1)
        self.assertEqual(r["lift_only_leaves"], 1)
        self.assertTrue(verify_cover(d, y, 1, 1, r["leaves"]))

    def test_center_zero_saturation_and_equality(self):
        y = [[(-F(1, 2), F(1, 2))]]
        d, ny, tau, _ = old.normalize([F(1, 3)], y, 1, 0)
        self.assertEqual(lifted_lower_matrix(d, ny, tau), [[F(1, 12)]])
        self.assertEqual(certify([F(1, 3)], y, 1, 0)["status"], "CERTIFIED")
        self.assertEqual(certify([F(1, 4)], y, 1, 0, max_nodes=7)["status"],
                         "INCONCLUSIVE")
        self.assertFalse(verify_cover([F(1, 4)], y, 1, 0, [""]))
        self.assertEqual(certify([1, 2], [[], []], 1, 0)["status"], "CERTIFIED")

    def test_zero_radius_exact_and_weighted_diagonal(self):
        d = [F(3, 2), F(4, 3)]
        y = [[F(-3, 7), F(2, 5)], [F(1, 4), F(-5, 8)]]
        nd, ny, tau, _ = old.normalize(d, [[(v,v) for v in row] for row in y],
                                       F(2, 3), 1)
        self.assertEqual(lifted_lower_matrix(nd, ny, tau), exact_form(d, y, tau))

    def test_rotating_line_and_invalid_cover(self):
        y = [[(-2, 2), (0, 0)], [(1, 1), (F(1, 4), F(1, 4))]]
        r = certify([1, 1], y, 1, 1)
        self.assertEqual(r["status"], "CERTIFIED")
        self.assertTrue(verify_cover([1, 1], y, 1, 1, r["leaves"]))
        self.assertLessEqual(r["nodes"], old.certify([1, 1], y, 1, 1)["nodes"])
        for bad in ((), [""], list(r["leaves"][:-1]),
                    list(r["leaves"])+[r["leaves"][0]], ["x"]):
            self.assertFalse(verify_cover([1, 1], y, 1, 1, bad))
        self.assertEqual(certify([1, 1], y, 1, 1, max_depth=0)["status"],
                         "INCONCLUSIVE")

    def test_input_and_budget_guards(self):
        for bad in ([[(False, 1)]], [[(0.0, 1)]], [[(2, 1)]],
                    [[(0, 2**129)]]):
            with self.assertRaises(ValueError):
                certify([1], bad, 1, 0)
        for cap in (0, 512, True):
            with self.assertRaises(ValueError):
                certify([1], [[(0, 0)]], 1, 0, max_nodes=cap)

    def test_exact_loewner_regression(self):
        rng = random.Random(41062026)
        samples = 0
        for case in range(72):
            n, m = (2 if case < 48 else 3), 2
            d = [F(rng.randint(1, 6), 2) for _ in range(n)]
            tau = F(rng.randint(1, 4), 4)
            box = []
            for i in range(n):
                row = []
                for j in range(m):
                    c = F(0) if case % 3 == 0 and j == 0 else F(rng.randint(-8, 8), 4)
                    r = F(rng.randint(0, 3), 8)
                    row.append((c-r, c+r))
                box.append(row)
            nd, ny, tau, _ = old.normalize(d, box, tau, 0)
            lower = lifted_lower_matrix(nd, ny, tau)
            corners = product(*(tuple(dict.fromkeys(e)) for row in ny for e in row))
            interior = [tuple(a+(b-a)*F(rng.randint(0, 8), 8)
                              for row in ny for a, b in row) for _ in range(5)]
            for vals in list(corners) + interior:
                y = [list(vals[i*m:(i+1)*m]) for i in range(n)]
                C = exact_form(d, y, tau)
                residual = [[C[i][k]-lower[i][k] for k in range(n)] for i in range(n)]
                self.assertEqual(old.inertia(residual)[1], 0)
                samples += 1
        self.assertGreater(samples, 1000)
        print("exact PSD corner/interior comparisons:", samples)


if __name__ == "__main__":
    unittest.main()
