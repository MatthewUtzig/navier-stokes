import itertools
import json
import unittest
from fractions import Fraction

from check_dss_bkm_minimum_peak import solve_peak, verify_peak


def receipt(a, b, w):
    return {"start": str(a), "end": str(b), "mass": str(w)}


def data(lower=(), upper=()):
    return {"lower": [receipt(*r) for r in lower],
            "upper": [receipt(*r) for r in upper]}


class PeakTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(solve_peak(data())["peak"], 0)

    def test_lower_only(self):
        d = data([(0, 2, 3), (1, 3, 4)])
        self.assertEqual(solve_peak(d)["peak"], 2)

    def test_zero_overlap(self):
        d = data([(0, 2, 2), (1, 3, 2)], [(1, 2, 0)])
        self.assertEqual(solve_peak(d)["peak"], 2)

    def test_fractional(self):
        d = data([("1/3", "4/3", "7/5"), ("4/3", "3/2", "1/3")])
        self.assertEqual(solve_peak(d)["peak"], 2)

    def test_rational_cycle(self):
        d = data([(0, 2, 2), (1, 3, 2)], [(1, 2, "1/3")])
        self.assertEqual(solve_peak(d)["peak"], Fraction(5, 3))

    def test_intrinsic_inconsistency(self):
        d = data([(0, 2, 3)], [(0, 2, 2)])
        out = solve_peak(d)
        self.assertEqual(out["status"], "intrinsic_inconsistency")
        self.assertTrue(verify_peak(d, out))

    def test_iteration_limit_rejects(self):
        with self.assertRaises(RuntimeError):
            solve_peak(data([(0, 1, 1)]), max_steps=1)

    def test_tamper_and_serialization(self):
        d = data([(0, 2, 2), (1, 3, 2)], [(1, 2, "1/3")])
        out = json.loads(json.dumps(solve_peak(d), default=str))
        self.assertTrue(verify_peak(d, out))
        out["peak"] = "1"
        with self.assertRaises(ValueError):
            verify_peak(d, out)
        out = solve_peak(d)
        out["witness_cycle"] = []
        with self.assertRaises(ValueError):
            verify_peak(d, out)

    def test_upper_only(self):
        self.assertEqual(solve_peak(data(upper=[(0, 1, 0)]))["peak"], 0)

    def test_independent_grid_oracle(self):
        # On this three-unit-cell grid, integer fixed edge weights give
        # cycle ratios with denominators 1, 2 or 3. Thus 6*K is integral
        # at the optimum; scaled graph constraints admit integral cell
        # masses there. Independently enumerate all possible scaled
        # integer cell masses using the total upper receipt.
        for l1, l2, u1, u2 in itertools.product(range(3), repeat=4):
            d = data([(0, 2, l1), (1, 3, l2)], [(1, 2, u1), (0, 3, u2)])
            cap = 6*u2
            best = None
            for a, b, c in itertools.product(range(cap+1), repeat=3):
                if a+b < 6*l1 or b+c < 6*l2 or b > 6*u1 or a+b+c > cap:
                    continue
                peak = max(a, b, c)
                best = peak if best is None else min(best, peak)
            out = solve_peak(d)
            if best is None:
                self.assertEqual(out["status"], "intrinsic_inconsistency")
            else:
                self.assertEqual(out["peak"], Fraction(best, 6))


if __name__ == "__main__":
    unittest.main()
