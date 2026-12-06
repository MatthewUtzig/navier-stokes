"""Fail-closed regression checks for the sanitized live Moana fleet snapshot."""
import json
from pathlib import Path
import unittest


EVIDENCE = Path(__file__).with_name("evidence") / "live-fleet-20261206.json"


class TestLiveFleetObservation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(EVIDENCE.read_text(encoding="utf-8"))

    def test_worker_roster_is_short(self):
        pool = self.data["worker_pool"]
        self.assertEqual(pool["expected_x24_workers"], 4)
        self.assertEqual(pool["observed_spec_eligible_workers"], 2)
        self.assertEqual(pool["missing_workers"], 2)

    def test_coordinator_topology_fails_closed(self):
        self.assertFalse(self.data["coordinator"]["vpc_matches_x24_worker_pool"])
        self.assertFalse(self.data["private_route_to_coordinator_verified"])

    def test_auxiliary_hosts_do_not_count_as_x24(self):
        for host in self.data["auxiliary_hosts"]:
            self.assertEqual(host["vcpus"], 64)
            self.assertFalse(host["counts_as_x24_worker"])

    def test_no_dispatch_or_bulk_sync_authorized(self):
        self.assertFalse(self.data["dispatch_authorized"])
        self.assertFalse(self.data["bulk_sync_authorized"])
        self.assertFalse(self.data["cross_vpc_data_transfer_attempted"])

    def test_runtime_is_not_misrepresented_as_installed(self):
        self.assertFalse(self.data["moana_runtime_installed_on_research_worker"])
        self.assertEqual(self.data["moana_preflight_tests_passed"], 31)
        self.assertEqual(self.data["moana_preflight_tests_total"], 31)


if __name__ == "__main__":
    unittest.main(verbosity=2)
