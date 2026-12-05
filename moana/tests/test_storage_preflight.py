"""Storage subcheck regression tests; no network or worker jobs."""
import tempfile
import unittest

from moana.fleet.storage_preflight import assess_storage, read_storage

GIB = 1 << 30


def sample(major, minor, total, free):
    return dict(device_major=major, device_minor=minor,
                total_bytes=total*GIB, available_bytes=free*GIB)


class StorageFeasibilityTests(unittest.TestCase):
    def check(self, root, home, scratch, root_floor=64*GIB,
              home_floor=32*GIB, scratch_floor=128*GIB):
        result = assess_storage(
            root, home, scratch,
            min_root_free_bytes=root_floor,
            min_home_free_bytes=home_floor,
            min_scratch_free_bytes=scratch_floor,
        )
        self.assertIs(result["dispatch_authorized"], False)
        self.assertEqual(result["storage_subcheck_passed"], not result["reasons"])
        return result

    def setUp(self):
        self.root = sample(8, 1, 526, 496)
        self.home = sample(8, 1, 526, 496)  # Sharing root is a valid layout.
        self.scratch = sample(8, 2, 3500, 1800)

    def test_pass_is_not_admission_and_home_may_share_root(self):
        result = self.check(self.root, self.home, self.scratch)
        self.assertEqual(result["state"], "storage_subcheck_passed")
        self.assertFalse(result["dispatch_authorized"])

    def test_x24_root_capacity_infeasible_even_if_empty(self):
        for available in (0, 2, 6, 30):
            result = self.check(
                sample(8, 1, 30, available), sample(8, 3, 526, 496), self.scratch
            )
            self.assertEqual(result["state"], "infeasible_configuration")
            self.assertIn("root_capacity_below_floor", result["reasons"])
            self.assertNotIn("root_available_below_floor", result["reasons"])

    def test_home_capacity_infeasible_even_if_empty(self):
        result = self.check(self.root, sample(8, 3, 16, 16), self.scratch)
        self.assertEqual(result["state"], "infeasible_configuration")
        self.assertIn("home_capacity_below_floor", result["reasons"])

    def test_root_temporary_pressure(self):
        result = self.check(
            sample(8, 1, 100, 20), sample(8, 3, 100, 100), self.scratch
        )
        self.assertEqual(result["state"], "insufficient_available")
        self.assertEqual(result["reasons"], ["root_available_below_floor"])

    def test_home_temporary_pressure(self):
        result = self.check(self.root, sample(8, 3, 100, 20), self.scratch)
        self.assertEqual(result["state"], "insufficient_available")
        self.assertEqual(result["reasons"], ["home_available_below_floor"])

    def test_infeasible_and_pressure_both_reported(self):
        result = self.check(
            sample(8, 1, 30, 2), sample(8, 3, 526, 496), sample(8, 2, 3500, 10)
        )
        self.assertEqual(result["state"], "infeasible_configuration")
        self.assertEqual(result["reasons"], ["root_capacity_below_floor", "scratch_available_below_floor"])

    def test_scratch_must_be_distinct_from_root_and_home(self):
        same_as_root = self.check(self.root, self.home, sample(8, 1, 526, 496))
        self.assertEqual(same_as_root["state"], "infeasible_configuration")
        self.assertIn("scratch_not_distinct_from_root_or_home", same_as_root["reasons"])
        same_as_home = self.check(
            self.root, sample(8, 3, 526, 496), sample(8, 3, 3500, 1800)
        )
        self.assertEqual(same_as_home["state"], "infeasible_configuration")
        self.assertIn("scratch_not_distinct_from_root_or_home", same_as_home["reasons"])

    def test_exact_boundary(self):
        result = self.check(
            sample(8, 1, 64, 64), sample(8, 1, 64, 64), sample(8, 2, 128, 128)
        )
        self.assertTrue(result["storage_subcheck_passed"])

    def test_invalid_root_sample_values(self):
        for value in (None, {}, [], True, {**self.root, "extra": 0},
                      {**self.root, "available_bytes": True},
                      {**self.root, "total_bytes": 0},
                      {**self.root, "available_bytes": -1},
                      {**self.root, "available_bytes": self.root["total_bytes"]+1},
                      {**self.root, "device_minor": -1},
                      {**self.root, "device_major": "8"},
                      {**self.root, "total_bytes": float("inf")}):
            with self.subTest(value=value):
                result = self.check(value, self.home, self.scratch)
                self.assertEqual(result["state"], "invalid_input")
                self.assertIn("root_sample_invalid", result["reasons"])

    def test_invalid_home_sample_fails_closed(self):
        result = self.check(self.root, None, self.scratch)
        self.assertEqual(result["state"], "invalid_input")
        self.assertIn("home_sample_invalid", result["reasons"])

    def test_invalid_floors(self):
        invalid = (None, True, 0, -1, 64.0, "64", float("nan"))
        for field in ("root_floor", "home_floor", "scratch_floor"):
            for floor in invalid:
                with self.subTest(field=field, floor=floor):
                    kwargs = {field: floor}
                    self.assertEqual(
                        self.check(self.root, self.home, self.scratch, **kwargs)["state"],
                        "invalid_input",
                    )

    def test_huge_integer_exact(self):
        result = self.check(
            self.root, self.home, self.scratch, root_floor=10**400
        )
        self.assertEqual(result["state"], "infeasible_configuration")

    def test_descriptor_sample_alias(self):
        # The same opened directory reports the same underlying device.
        with tempfile.TemporaryDirectory() as path:
            root = read_storage(path)
            home = read_storage(path)
            scratch = read_storage(path)
            self.assertEqual((root["device_major"], root["device_minor"]),
                             (home["device_major"], home["device_minor"]))
            result = self.check(root, home, scratch, 1, 1, 1)
            self.assertIn("scratch_not_distinct_from_root_or_home", result["reasons"])


if __name__ == "__main__":
    unittest.main()
