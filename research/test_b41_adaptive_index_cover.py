"""Synthetic exact-rational regressions; no actual Appendix B data."""
from fractions import Fraction as F
from itertools import product
import random
import unittest

from b41_adaptive_index_cover import certify, verify_cover, inertia, lower_matrix


class AdaptiveIndexTests(unittest.TestCase):
    def setUp(self):
        self.d = [1, 1]
        self.y = [[(-2, 2), (0, 0)], [(1, 1), (F(1, 4), F(1, 4))]]

    def test_rotating_positive_line(self):
        result = certify(self.d, self.y, 1, 1)
        self.assertEqual(result["status"], "CERTIFIED")
        self.assertEqual(result["nodes"], 11)
        self.assertEqual(result["depth"], 3)
        self.assertEqual(len(result["leaves"]), 6)
        self.assertTrue(verify_cover(self.d, self.y, 1, 1, result["leaves"]))
        self.assertEqual(certify(self.d, self.y, 1, 1, max_depth=0)["status"],
                         "INCONCLUSIVE")

    def test_bad_cover(self):
        leaves = certify(self.d, self.y, 1, 1)["leaves"]
        for bad in (leaves[:-1], leaves+leaves[:1], leaves+("",), ("",),
                    ("not-binary",), ("0"*25,), ()):
            self.assertFalse(verify_cover(self.d, self.y, 1, 1, bad))

    def test_exact_equality_not_positive(self):
        self.assertEqual(certify([1], [[(1, 1)]], 1, 0)["status"],
                         "INCONCLUSIVE")
        self.assertFalse(verify_cover([1], [[(1, 1)]], 1, 0, [""]))
        self.assertEqual(certify([1, 2], [[], []], 1, 0)["status"], "CERTIFIED")

    def test_resource_and_input_guards(self):
        self.assertEqual(certify(self.d, self.y, 1, 1, max_nodes=2)["status"],
                         "INCONCLUSIVE")
        for y in [[[(0.0, 1)]], [[(False, 1)]], [[(2, 1)]],
                  [[(0, 2**129)]]]:
            with self.assertRaises(ValueError):
                certify([1], y, 1, 0)
        with self.assertRaises(ValueError):
            certify([1], [[(0, 0)]], 1, 0, max_nodes=512)

    def test_two_by_two_pivot(self):
        self.assertEqual(inertia([[0, 1], [1, 0]]), (1, 1, 0))
        self.assertEqual(inertia([[0, 0], [0, 0]]), (0, 0, 2))
        self.assertEqual(inertia([[2, 2], [2, 2]]), (1, 0, 1))
        self.assertEqual(inertia([[0, 1, 2], [1, 0, 3], [2, 3, 0]]), (1, 2, 0))

    def test_random_known_congruences(self):
        rng = random.Random(4105)
        for _ in range(200):
            n = rng.randint(1, 6)
            diagonal = [rng.randint(-2, 2) for i in range(n)]
            # Triangular matrix with unit diagonal is invertible.
            t = [[F(int(i == j)) if j <= i else F(rng.randint(-3, 3), 2)
                  for j in range(n)] for i in range(n)]
            a = [[sum(diagonal[k]*t[k][i]*t[k][j] for k in range(n))
                  for j in range(n)] for i in range(n)]
            expect = tuple(sum((x > 0, x < 0, x == 0)[j]
                               for x in diagonal) for j in range(3))
            self.assertEqual(inertia(a), expect)

    def test_accepted_boxes_against_vertices(self):
        rng = random.Random(4106)
        accepted = vertices = 0
        for _ in range(100):
            d = [F(rng.randint(2, 8), 2) for _ in range(2)]
            y = []
            for _ in range(2):
                row = []
                for _ in range(2):
                    c = F(rng.randint(-4, 4), 4)
                    r = F(rng.randint(0, 2), 8)
                    row.append((c-r, c+r))
                y.append(row)
            b = rng.randint(0, 1)
            result = certify(d, y, 1, b, max_nodes=31, max_depth=6)
            if result["status"] != "CERTIFIED":
                continue
            accepted += 1
            self.assertTrue(verify_cover(d, y, 1, b, result["leaves"]))
            for v in product(*(list(set(e)) for row in y for e in row)):
                p = [[(v[2*i+j],)*2 for j in range(2)] for i in range(2)]
                self.assertGreaterEqual(inertia(lower_matrix(d, p, F(1)))[0], 2-b)
                vertices += 1
        self.assertGreater(accepted, 30)
        self.assertGreater(vertices, 200)
        print("accepted boxes:", accepted, "exact vertex regressions:", vertices)


if __name__ == "__main__":
    unittest.main()
