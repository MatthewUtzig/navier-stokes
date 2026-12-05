import itertools
import json
import unittest
from fractions import Fraction

from check_dss_overlapping_bkm_budget import aggregate, parse_receipt, verify


def receipt(a, b, w, high=None, norm=1):
    return {"start": str(a), "end": str(b), "low": str(w),
            "high": str(w if high is None else high), "norm_upper": str(norm)}


class BudgetTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(aggregate([]), {"budget": 0, "selected": [], "cells": []})

    def test_example(self):
        rows = [receipt(0, 2, 6), receipt(0, 1, 4), receipt(1, 2, 4),
                receipt("1/2", "3/2", 7)]
        out = aggregate(rows)
        self.assertEqual(out["budget"], 8)
        self.assertEqual(out["selected"], [1, 2])

    def test_duplicate_and_nested(self):
        rows = [receipt(0, 3, 7), receipt(1, 2, 8),
                receipt(1, 2, 8), receipt(1, 2, 3)]
        self.assertEqual(aggregate(rows)["budget"], 8)

    def test_signed_and_norm(self):
        rows = [receipt(0, 1, -9, -6, 4),
                receipt(1, 2, -1, 1, 3), receipt(2, 3, 2, 9, 3)]
        self.assertEqual(aggregate(rows)["budget"], Fraction(13, 6))

    def test_rational_and_gaps(self):
        rows = [receipt("1/10", "1/5", "1/7"),
                receipt("13/10", "7/5", "2/9")]
        out = aggregate(rows)
        self.assertEqual(out["budget"], Fraction(23, 63))
        self.assertEqual(out["cells"][1][2], 0)

    def test_input_validation(self):
        base = receipt(0, 1, 2)
        for key, bad in [("start", -1), ("end", 0), ("low", 3),
                         ("norm_upper", 0), ("norm_upper", -1),
                         ("low", 0.5), ("low", True), ("end", "1/0")]:
            with self.subTest(key=key, bad=bad):
                with self.assertRaises((ValueError, ZeroDivisionError)):
                    aggregate([{**base, key: bad}])
        with self.assertRaises(ValueError):
            aggregate([{**base, "unexpected": "0"}])

    def test_certificate_serialized(self):
        rows = [receipt(0, 1, "3/7"), receipt(1, 2, "2/3")]
        out = json.loads(json.dumps(aggregate(rows), default=str))
        self.assertTrue(verify(rows, out))
        out["budget"] = 1.0
        with self.assertRaises(ValueError):
            verify(rows, out)

    def test_forged_double_count_rejected(self):
        rows = [receipt(0, 2, 2), receipt(1, 3, 2)]
        out = aggregate(rows)
        out["selected"] = [0, 1]
        out["budget"] = 4
        with self.assertRaises(ValueError):
            verify(rows, out)

    def test_forged_cell_mass_rejected(self):
        rows = [receipt(0, 1, 2), receipt(1, 2, 1)]
        out = aggregate(rows)
        out["cells"] = [(0, 1, 0), (1, 2, 3)]
        with self.assertRaises(ValueError):
            verify(rows, out)

    def test_bruteforce_subfamilies(self):
        # Independent exhaustive enumeration; no recurrence used in oracle.
        grid = [(a, b) for a in range(3) for b in range(a+1, 4)]
        for weights in itertools.product((0, 1, 2), repeat=len(grid)):
            rows = [receipt(a, b, w) for (a, b), w in zip(grid, weights)]
            windows = [parse_receipt(row) for row in rows]
            best = Fraction(0)
            for flags in itertools.product((0, 1), repeat=len(grid)):
                chosen = sorted(w for w, flag in zip(windows, flags) if flag)
                if all(x[1] <= y[0] for x, y in zip(chosen, chosen[1:])):
                    best = max(best, sum((w[2] for w in chosen), Fraction(0)))
            self.assertEqual(aggregate(rows)["budget"], best)


if __name__ == "__main__":
    unittest.main()
