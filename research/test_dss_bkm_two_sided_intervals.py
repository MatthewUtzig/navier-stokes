import itertools
import json
import unittest
from fractions import Fraction

from check_dss_bkm_two_sided_intervals import solve, verify


def receipt(a, b, w):
    return {"start": str(a), "end": str(b), "mass": str(w)}


def data(lower=(), upper=()):
    return {"lower": [receipt(*r) for r in lower],
            "upper": [receipt(*r) for r in upper]}


class TwoSidedTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(solve(data())["budget"], 0)

    def test_overlap_capacity(self):
        low = [(0, 2, 2), (1, 3, 2)]
        for upper, expected in [([], 2), ([(1, 2, 1)], 3), ([(1, 2, 0)], 4)]:
            out = solve(data(low, upper))
            self.assertEqual(out["budget"], expected)
            self.assertTrue(verify(data(low, upper), out))

    def test_rational(self):
        d = data([(0, 2, "3/2"), (1, 3, "4/3")], [(1, 2, "1/5")])
        self.assertEqual(solve(d)["budget"], Fraction(79, 30))

    def test_direct_contradiction(self):
        d = data([(0, 1, 3)], [(0, 1, 2)])
        out = solve(d)
        self.assertEqual(out["status"], "inconsistent")
        self.assertTrue(verify(d, out))

    def test_indirect_contradiction(self):
        d = data([(0, 1, 2), (1, 2, 2)], [(0, 2, 3)])
        self.assertEqual(solve(d)["status"], "inconsistent")

    def test_zero_cycle_is_feasible(self):
        d = data([(0, 1, 2), (1, 2, 1)], [(0, 2, 3), (0, 1, 2)])
        self.assertEqual(solve(d)["budget"], 3)

    def test_only_upper_and_gaps(self):
        d = data(upper=[(0, 1, 0), (2, 3, 4)])
        self.assertEqual(solve(d)["budget"], 0)

    def test_serialized_and_tampered(self):
        d = data([(0, 2, 2), (1, 3, 2)], [(1, 2, 1)])
        out = json.loads(json.dumps(solve(d), default=str))
        self.assertTrue(verify(d, out))
        out["budget"] = "4"
        with self.assertRaises(ValueError):
            verify(d, out)
        out = solve(d)
        out["path"] = []
        with self.assertRaises(ValueError):
            verify(d, out)
        out = solve(d)
        out["cells"][0] = (0, 1, -1)
        with self.assertRaises(ValueError):
            verify(d, out)

    def test_false_cycle(self):
        d = data([(0, 1, 1)], [(0, 1, 1)])
        with self.assertRaises(ValueError):
            verify(d, {"status": "inconsistent", "cycle": [1, 2]})

    def test_bad_data(self):
        base = receipt(0, 1, 2)
        for key, value in [("start", -1), ("end", 0), ("mass", -1),
                           ("mass", 0.5), ("mass", True), ("mass", "1/0")]:
            with self.subTest(key=key, value=value):
                with self.assertRaises((ValueError, ZeroDivisionError)):
                    solve({"lower": [{**base, key: value}], "upper": []})

    def test_independent_integer_cell_oracle(self):
        # Exhaustively enumerate actual integer cell masses on a 3-cell
        # grid. With integer edge weights a feasible optimum is integral.
        # A simple optimal path uses each lower edge at most once, so
        # the sum of all lower weights bounds the minimum whenever feasible.
        for l1, l2, l3, u1, u2, u3 in itertools.product(range(3), repeat=6):
            low = [(0, 2, l1), (1, 3, l2), (0, 1, l3)]
            up = [(1, 2, u1), (0, 3, u2), (2, 3, u3)]
            cap = l1 + l2 + l3
            best = None
            for masses in itertools.product(range(cap+1), repeat=3):
                if any(sum(masses[a:b]) < w for a, b, w in low):
                    continue
                if any(sum(masses[a:b]) > w for a, b, w in up):
                    continue
                v = sum(masses)
                best = v if best is None else min(best, v)
            out = solve(data(low, up))
            if best is None:
                self.assertEqual(out["status"], "inconsistent")
            else:
                self.assertEqual(out["budget"], best)


if __name__ == "__main__":
    unittest.main()
