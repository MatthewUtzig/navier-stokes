"""Focused exact-rational regressions for rank-slack perturbation."""
import random
import unittest
from fractions import Fraction as F
from itertools import product

from b41_adaptive_index_cover import certify, inertia
from b41_adaptive_cover_margin import expanded_margin
from b41_rank_slack_perturbation import verify_perturbation as verify


def points(a):
    return [[(F(v), F(v)) for v in row] for row in a]


def check_point(d, y, b, mu):
    h = [[(1-mu)*d[i]*(i == j) -
          sum(y[i][k]*y[j][k] for k in range(len(y[0])))
          for j in range(len(d))] for i in range(len(d))]
    return inertia(h)[0] >= len(d)-b


class TestPerturbation(unittest.TestCase):
    def test_large_discarded_direction(self):
        y = points([[100, 0], [0, F(1, 4)]])
        e = [[F(1, 100)]*2 for _ in range(2)]
        self.assertEqual(expanded_margin([1, 1], y, 1, 1, [""],
                                         F(3, 4), e), 0)
        self.assertTrue(verify([1, 1], y, 1, 1, [""],
                               F(3, 4), 1, e, F(1, 2)))
        for signs in product([-1, 1], repeat=4):
            z = [[y[i][j][0]+signs[2*i+j]*e[i][j] for j in range(2)]
                 for i in range(2)]
            self.assertTrue(check_point([1, 1], z, 1, F(1, 2)))

    def test_rank_slack(self):
        y = points([[0]*3 for _ in range(3)])
        e = [[0]*3 for _ in range(3)]
        args = ([1]*3, y, 1, 0, [""], F(1, 2))
        self.assertTrue(verify(*args, 1, e, F(1, 2), ignored_cols=[0]))
        self.assertFalse(verify(*args, 0, e, F(1, 2), ignored_cols=[0]))
        self.assertFalse(verify(*args, 1, e, F(1, 2),
                                ignored_rows=[0], ignored_cols=[0]))
        self.assertTrue(verify(*args, 2, e, F(1, 2),
                               ignored_rows=[0], ignored_cols=[0]))
        for a, b, c in product([-10**6, 10**6], repeat=3):
            self.assertTrue(check_point([1]*3, [[a, 0, 0], [b, 0, 0],
                                                [c, 0, 0]], 1, F(1, 2)))

    def test_exact_proposed_norm_bound(self):
        y = points([[0, 0], [0, 0]])
        args = ([1, 1], y, 1, 0, [""], F(3, 4), 0,
                [[F(1, 10), F(1, 10)], [0, F(1, 10)]], F(11, 20))
        self.assertFalse(verify(*args))
        self.assertTrue(verify(*args, beta=F(27, 1000)))
        self.assertFalse(verify(*args, beta=F(26, 1000)))

    def test_boundary_and_no_columns(self):
        args = ([1], points([[0]]), 1, 0, [""], F(3, 4),
                0, [[F(1, 4)]])
        self.assertTrue(verify(*args, F(7, 16), beta=F(1, 16)))
        self.assertFalse(verify(*args, F(7, 16)+F(1, 1000)))
        self.assertFalse(verify(*args, F(7, 16), beta=F(1, 16)-F(1, 1000)))
        self.assertTrue(verify([1], [[]], 1, 0, [""], F(1, 2),
                               0, [[]], F(1, 2), beta=0))

    def test_invalid_inputs(self):
        args = ([1, 1], points([[0], [0]]), 1, 0, [""], F(1, 2),
                1, [[0], [0]], F(1, 2))
        for kwargs in ({"ignored_rows": [0, 0]}, {"ignored_cols": [1]},
                       {"ignored_rows": [False]}, {"beta": 0.5},
                       {"beta": -1}):
            with self.assertRaises(ValueError):
                verify(*args, **kwargs)
        self.assertFalse(verify(*args[:4], ["0"], *args[5:]))
        self.assertFalse(verify(*args[:5], 1, *args[6:]))

    def test_random_rational_points(self):
        rng = random.Random(1205)
        accepted = 0
        for _ in range(180):
            n, m = 3, 2
            d = [rng.randint(1, 4) for i in range(n)]
            y = points([[F(rng.randint(-4, 4), 3) for j in range(m)]
                        for i in range(n)])
            b0 = rng.choice([0, 1])
            b = b0+1
            eta = F(1, 4)
            e = [[F(rng.randint(0, 2), 40) for j in range(m)] for i in range(n)]
            mu = F(1, 16)
            row = rng.randrange(n)
            if not verify(d, y, 1, b0, [""], eta, b, e, mu,
                          ignored_rows=[row]):
                continue
            accepted += 1
            for signs in product([-1, 1], repeat=n*m):
                z = [[y[i][j][0] + signs[i*m+j] *
                      (10**5 if i == row else e[i][j])
                      for j in range(m)] for i in range(n)]
                self.assertTrue(check_point(d, z, b, mu))
        self.assertGreaterEqual(accepted, 20)

    def test_interval_cover(self):
        y = [[(F(-2), F(2)), (F(0), F(0))],
             [(F(1), F(1)), (F(1, 4), F(1, 4))]]
        rec = certify([1, 1], y, 1, 1)
        self.assertEqual(rec["status"], "CERTIFIED")
        self.assertTrue(verify([1, 1], y, 1, 1, rec["leaves"], F(1, 20),
                               1, [[F(1, 1000)]*2]*2, F(1, 25)))


if __name__ == "__main__":
    unittest.main()
