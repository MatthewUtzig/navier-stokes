#!/usr/bin/env python3
from fractions import Fraction as F
import random
import unittest

from check_b41_sign_product_vertices import certify
from check_b41_box_vertex_positivity import certify as full


class SignProductTests(unittest.TestCase):
    def test_dense_four_by_four(self):
        n = 4
        I = [[int(i == j) for j in range(n)] for i in range(n)]
        box = [[[F(-1, 10), F(1, 10)] for i in range(n)] for j in range(n)]
        r = certify([1]*n, I, box, eta=F(3, 4))
        self.assertEqual(r["vertices"], 128)
        self.assertEqual(r["uncertain_entries"], 16)
        self.assertEqual(r["active_graph_vertices"], 8)
        self.assertEqual(r["connected_components"], 1)
        with self.assertRaisesRegex(ValueError, "vertex budget"):
            full([1]*n, I, box)
        with self.assertRaisesRegex(ValueError, "vertex budget"):
            certify([1]*n, I, box, max_vertices=127)

    def test_disconnected_and_degenerate(self):
        box = [[[0,1],[0,0],[0,0]], [[0,0],[0,1],[0,1]]]
        r = certify([4,4,4], [[1],[1],[1]], box)
        self.assertEqual(r["vertices"], 8)
        self.assertEqual(r["connected_components"], 2)
        self.assertEqual(certify([1], [[1]], [])["vertices"], 1)

    def test_bad_corner_and_margin(self):
        for box, eta in [([[[0,2]]],0),([[[1,1]]],0),
                         ([[[F(1,2),F(1,2)]]],F(3,4))]:
            with self.assertRaisesRegex(ValueError,"nonpositive"):
                certify([1], [[1]], box, eta=eta)
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            certify([1,1], [[1,1],[0,0]], [])

    def test_malformed(self):
        for d, K, box in [([0],[[1]],[]), ([1],[[True]],[]),
                          ([1],[[1]],[[[0.0,1]]]),
                          ([1],[[1]],[[[2,1]]])]:
            with self.assertRaises(ValueError):
                certify(d,K,box)
        with self.assertRaises(ValueError):
            certify([1],[[1]],[],eta=-1)
        with self.assertRaises(ValueError):
            certify([1],[[1]],[],max_vertices=4097)

    def test_exact_equivalence_differential(self):
        rng = random.Random(20261205)
        counts = [0,0]
        def result(fn, d, K, box, eta):
            try:
                fn(d,K,box,eta=eta)
                return True
            except ValueError as exc:
                if "nonpositive" not in str(exc):
                    raise
                return False
        for _ in range(64):
            n, m = rng.randint(1,3), rng.randint(1,2)
            k = rng.randint(1,n)
            d = [rng.randint(1,6) for i in range(n)]
            K = [[rng.randint(-1,1) for j in range(k)] for i in range(n)]
            box = []
            for j in range(m):
                col = []
                for i in range(n):
                    center = F(rng.randint(-3,3), 4)
                    radius = F(rng.randint(0,2),4)
                    col.append([center-radius,center+radius])
                box.append(col)
            eta = F(rng.randint(0,2),4)
            expected = result(full,d,K,box,eta)
            self.assertEqual(result(certify,d,K,box,eta),expected)
            counts[int(expected)] += 1
        self.assertTrue(all(counts), counts)


if __name__ == "__main__":
    unittest.main(verbosity=2)
