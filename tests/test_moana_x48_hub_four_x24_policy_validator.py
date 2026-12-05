import json
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.moana_x24_fleet.validate_x48_hub_four_x24_policy import (
    EXPECTED_WORKERS,
    validate_x48_hub_four_x24_policy,
)

TEMPLATE = ROOT / "research" / "moana_x48_hub_four_x24_policy.template.json"


class X48FourX24PolicyTests(unittest.TestCase):
    def setUp(self):
        self.policy = json.loads(TEMPLATE.read_text(encoding="utf-8"))

    def test_template_passes(self):
        self.assertEqual(validate_x48_hub_four_x24_policy(self.policy), [])

    def test_exact_four_worker_roster_required(self):
        policy = deepcopy(self.policy)
        del policy["workers"]["x24-04"]
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("exactly" in error for error in errors))

    def test_x48_cannot_be_a_compute_worker(self):
        policy = deepcopy(self.policy)
        policy["workers"]["x48"] = policy["workers"].pop("x24-04")
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("exactly" in error for error in errors))

    def test_worker_must_remain_disabled(self):
        policy = deepcopy(self.policy)
        policy["workers"]["x24-01"]["enabled"] = True
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("enabled must remain false" in error for error in errors))

    def test_job_caps_are_hard_limits(self):
        policy = deepcopy(self.policy)
        policy["per_job_limits"]["cpu_slots"] = 2
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("cpu_slots must equal 1" in error for error in errors))

    def test_global_job_cap_is_two(self):
        policy = deepcopy(self.policy)
        policy["capacity"]["global_active_job_cap"] = 3
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("global_active_job_cap must equal 2" in error for error in errors))

    def test_public_worker_address_rejected(self):
        policy = deepcopy(self.policy)
        policy["workers"]["x24-01"]["private_address"] = "8.8.8.8"
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("private VPC address" in error for error in errors))

    def test_duplicate_machine_identity_rejected(self):
        policy = deepcopy(self.policy)
        policy["workers"]["x24-02"]["machine_id"] = policy["workers"]["x24-01"]["machine_id"]
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("machine_id must be unique" in error for error in errors))

    def test_cross_az_worker_rejected(self):
        policy = deepcopy(self.policy)
        policy["workers"]["x24-03"]["availability_zone"] = "us-east-1b"
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("availability zone" in error for error in errors))

    def test_security_flags_cannot_be_disabled(self):
        policy = deepcopy(self.policy)
        policy["require_mtls"] = False
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("require_mtls must be true" in error for error in errors))

    def test_unknown_top_level_field_rejected(self):
        policy = deepcopy(self.policy)
        policy["allow_public_network"] = True
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("keys mismatch" in error for error in errors))

    def test_network_access_must_remain_disabled(self):
        policy = deepcopy(self.policy)
        policy["per_job_limits"]["network_access"] = "internet"
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("network_access must equal 'none'" in error for error in errors))

    def test_malformed_identity_types_return_errors_not_exceptions(self):
        policy = deepcopy(self.policy)
        policy["coordinator_machine_id"] = {}
        policy["coordinator_private_address"] = []
        policy["workers"]["x24-01"]["private_address"] = {}
        errors = validate_x48_hub_four_x24_policy(policy)
        self.assertTrue(any("coordinator_machine_id" in error for error in errors))
        self.assertTrue(any("coordinator_private_address" in error for error in errors))
        self.assertTrue(any("x24-01.private_address" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
