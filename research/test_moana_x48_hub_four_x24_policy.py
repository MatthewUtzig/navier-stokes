"""Run with PYTHONPATH set to the patched Moana release directory."""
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

    def test_admission_floors_are_preserved(self):
        admission = load_template()["admission"]
        self.assertGreaterEqual(admission["min_scratch_free_gib"], 32)
        self.assertGreaterEqual(admission["min_available_memory_gib"], 16)
        self.assertLessEqual(admission["max_load_per_cpu"], 0.875)
        self.assertLessEqual(admission["max_cpu_psi"], 20.0)
        self.assertLessEqual(admission["max_io_psi"], 15.0)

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
        with self.assertRaises(ValueError):
            validate_policy(policy)

    def test_existing_x24_policies_remain_compatible(self):
        validate_policy(load_moana_policy("four_host_policy.json"))
        validate_policy(load_moana_policy("five_machine_packing_policy.json"))


if __name__ == "__main__":
    unittest.main()
