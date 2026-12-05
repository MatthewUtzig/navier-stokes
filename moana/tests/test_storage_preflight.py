"""Storage subcheck regression tests; no network or worker jobs."""
import tempfile
import unittest

from moana.fleet.storage_preflight import assess_storage, read_storage

GIB = 1 << 30


def sample(major, minor, total, free):
    return dict(device_major=major, device_minor=minor,
                total_bytes=total*GIB, available_bytes=free*GIB)


class StorageFeasibilityTests(unittest.TestCase):
    def check(self, root, scratch, root_floor=64*GIB, scratch_floor=128*GIB):
        result = assess_storage(root, scratch, min_root_free_bytes=root_floor,
                                min_scratch_free_bytes=scratch_floor)
        self.assertIs(result["dispatch_authorized"], False)
        self.assertEqual(result["storage_subcheck_passed"], not result["reasons"])
        return result

    def setUp(self):
        self.root = sample(8, 1, 526, 496)
        self.scratch = sample(8, 2, 3500, 1800)

    def test_pass_is_not_admission(self):
        self.assertEqual(self.check(self.root, self.scratch)["state"],
                         "storage_subcheck_passed")

    def test_x24_capacity_infeasible_even_if_empty(self):
        for available in (0, 2, 6, 30):
            r = self.check(sample(8, 1, 30, available), self.scratch)
            self.assertEqual(r["state"], "infeasible_configuration")
            self.assertIn("root_capacity_below_floor", r["reasons"])
            self.assertNotIn("root_available_below_floor", r["reasons"])

    def test_temporary_pressure(self):
        r = self.check(sample(8, 1, 100, 20), self.scratch)
        self.assertEqual(r["state"], "insufficient_available")
        self.assertEqual(r["reasons"], ["root_available_below_floor"])

    def test_infeasible_and_pressure_both_reported(self):
        r = self.check(sample(8, 1, 30, 2), sample(8, 2, 3500, 10))
        self.assertEqual(r["state"], "infeasible_configuration")
        self.assertEqual(r["reasons"], ["root_capacity_below_floor",
                                        "scratch_available_below_floor"])

    def test_same_device_is_not_distinct(self):
        r = self.check(self.root, sample(8, 1, 526, 496))
        self.assertEqual(r["state"], "infeasible_configuration")
        self.assertIn("scratch_not_distinct_from_root", r["reasons"])

    def test_exact_boundary(self):
        r = self.check(sample(8, 1, 64, 64), sample(8, 2, 128, 128))
        self.assertTrue(r["storage_subcheck_passed"])

    def test_invalid_sample_values(self):
        for value in (None, {}, [], True, {**self.root, "extra": 0},
                      {**self.root, "available_bytes": True},
                      {**self.root, "total_bytes": 0},
                      {**self.root, "available_bytes": -1},
                      {**self.root, "available_bytes": self.root["total_bytes"]+1},
                      {**self.root, "device_minor": -1},
                      {**self.root, "device_major": "8"},
                      {**self.root, "total_bytes": float("inf")}):
            with self.subTest(value=value):
                r = self.check(value, self.scratch)
                self.assertEqual(r["state"], "invalid_input")
                self.assertIn("root_sample_invalid", r["reasons"])

    def test_invalid_floors(self):
        for floor in (None, True, 0, -1, 64.0, "64", float("nan")):
            with self.subTest(floor=floor):
                self.assertEqual(self.check(self.root, self.scratch, floor)["state"],
                                 "invalid_input")

    def test_huge_integer_exact(self):
        r = self.check(self.root, self.scratch, 10**400)
        self.assertEqual(r["state"], "infeasible_configuration")

    def test_descriptor_sample_alias(self):
        # Same directory always has the same device identity.
        with tempfile.TemporaryDirectory() as path:
            a = read_storage(path)
            b = read_storage(path)
            self.assertEqual((a["device_major"], a["device_minor"]),
                             (b["device_major"], b["device_minor"]))
            r = self.check(a, b, 1, 1)
            self.assertIn("scratch_not_distinct_from_root", r["reasons"])


if __name__ == "__main__":
    unittest.main()
