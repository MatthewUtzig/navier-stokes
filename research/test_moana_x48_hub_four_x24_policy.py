"""Run with PYTHONPATH set to the matching patched Moana release directory."""
import json
from pathlib import Path
import unittest

import federation_coordinator
from federation_coordinator import validate_policy


ROOT = Path(__file__).resolve().parent
MOANA_ROOT = Path(federation_coordinator.__file__).resolve().parent


def load_template():
    return json.loads((ROOT / "moana_x48_hub_four_x24_policy.template.json").read_text())


def load_moana_policy(name):
    return json.loads((MOANA_ROOT / name).read_text())


class X48HubFourX24PolicyTests(unittest.TestCase):
    def test_x48_hub_policy_validates(self):
        validate_policy(load_template())

    def test_x48_is_not_a_compute_worker(self):
        policy = load_template()
        self.assertEqual(policy["coordinator_id"], "x48")
        self.assertEqual(set(policy["workers"]), {
            "x24-01", "x24-02", "x24-03", "x24-04"
        })
        self.assertNotIn("x48", policy["workers"])

    def test_all_unprovisioned_workers_start_disabled(self):
        policy = load_template()
        self.assertTrue(all(not w["enabled"] for w in policy["workers"].values()))

    def test_placeholder_machine_ids_are_unique_and_well_formed(self):
        policy = load_template()
        ids = [w["machine_id"] for w in policy["workers"].values()]
        self.assertEqual(len(set(ids)), 4)
        self.assertTrue(all(
            len(value) == 32 and all(c in "0123456789abcdef" for c in value)
            for value in ids
        ))

    def test_per_job_and_global_limits_are_conservative(self):
        policy = load_template()
        self.assertLessEqual(policy["per_job_limits"]["cpu_slots"], 1)
        self.assertLessEqual(policy["per_job_limits"]["memory_gib"], 4)
        self.assertEqual(policy["per_job_limits"]["io_slots"], 1)
        self.assertEqual(policy["per_job_limits"]["gpu_slots"], 0)
        self.assertLessEqual(policy["capacity"]["global_active_job_cap"], 2)
        self.assertLessEqual(policy["capacity"]["per_worker_active_job_cap"], 1)

    def test_admission_gates_are_strict(self):
        admission = load_template()["admission"]
        self.assertGreaterEqual(admission["min_scratch_free_gib"], 128)
        self.assertGreaterEqual(admission["min_available_memory_gib"], 32)
        self.assertLessEqual(admission["max_load_per_cpu"], 0.5)
        self.assertLessEqual(admission["max_cpu_psi"], 5.0)
        self.assertLessEqual(admission["max_io_psi"], 5.0)
        self.assertLessEqual(admission["max_root_used_percent"], 85.0)
        self.assertLessEqual(admission["max_telemetry_age_seconds"], 15.0)

    def test_validator_rejects_weakened_x48_limits(self):
        mutations = (
            ("cpu_slots", lambda p: p["per_job_limits"].__setitem__("cpu_slots", 2)),
            ("memory_gib", lambda p: p["per_job_limits"].__setitem__("memory_gib", 8)),
            ("global_active_job_cap", lambda p: p["capacity"].__setitem__("global_active_job_cap", 4)),
            ("per_worker_active_job_cap", lambda p: p["capacity"].__setitem__("per_worker_active_job_cap", 2)),
            ("max_load_per_cpu", lambda p: p["admission"].__setitem__("max_load_per_cpu", 0.875)),
            ("max_cpu_psi", lambda p: p["admission"].__setitem__("max_cpu_psi", 20.0)),
            ("max_io_psi", lambda p: p["admission"].__setitem__("max_io_psi", 15.0)),
            ("max_root_used_percent", lambda p: p["admission"].__setitem__("max_root_used_percent", 98.0)),
            ("max_telemetry_age_seconds", lambda p: p["admission"].__setitem__("max_telemetry_age_seconds", 60.0)),
            ("min_available_memory_gib", lambda p: p["admission"].__setitem__("min_available_memory_gib", 16)),
            ("min_scratch_free_gib", lambda p: p["admission"].__setitem__("min_scratch_free_gib", 32)),
        )
        for name, mutate in mutations:
            with self.subTest(name=name):
                policy = load_template()
                mutate(policy)
                with self.assertRaises(ValueError):
                    validate_policy(policy)

    def test_rejects_incomplete_x24_roster(self):
        policy = load_template()
        policy["workers"].pop("x24-04")
        with self.assertRaises(ValueError):
            validate_policy(policy)

    def test_rejects_x48_in_compute_roster(self):
        policy = load_template()
        policy["workers"]["x48"] = policy["workers"].pop("x24-04")
        with self.assertRaises(ValueError):
            validate_policy(policy)

    def test_rejects_legacy_schema_for_x48_hub(self):
        policy = load_template()
        policy["schema"] = "moana.federation.policy.v1"
        policy.pop("capacity")
        policy.pop("per_job_limits")
        policy["global_limits"] = {"max_jobs": 4, "cpu_slots": 8, "io_slots": 4, "memory_gib": 32, "gpu_slots": 0}
        policy["per_host_limits"] = {"max_jobs": 1, "cpu_slots": 2, "io_slots": 1, "memory_gib": 8, "gpu_slots": 0}
        with self.assertRaises(ValueError):
            validate_policy(policy)

    def test_existing_x24_policies_remain_compatible(self):
        validate_policy(load_moana_policy("four_host_policy.json"))
        validate_policy(load_moana_policy("five_machine_packing_policy.json"))


if __name__ == "__main__":
    unittest.main()
