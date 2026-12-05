import unittest

from moana_admission import plan_dispatch
from moana_policy_adapter import adapt_policy_v1_to_v2


LIVE_V1 = {
    "policy_version": 1,
    "dispatch_authorized": False,
    "worker_claim_authorized": False,
    "require_private_route": True,
    "same_vpc_required": True,
    "same_az_required": True,
    "public_route_allowed": False,
    "allow_cross_vpc_sync": False,
    "allow_cross_az_sync": False,
    "allow_bulk_artifact_sync": False,
    "metadata_sync_max_bytes": 65536,
    "max_cpu_psi_some_avg10": 10.0,
    "max_io_psi_some_avg10": 10.0,
    "max_load_per_cpu": 0.75,
    "min_memory_available_gib": 8.0,
    "min_free_scratch_gib": 32.0,
    "require_scratch_mount": True,
    "max_jobs": 1,
    "cpu_slots": 1,
    "io_slots": 1,
}


class MoanaPolicyAdapterTests(unittest.TestCase):
    def test_live_v1_policy_adapts_without_granting_dispatch(self):
        policy = adapt_policy_v1_to_v2(LIVE_V1)
        self.assertEqual(policy["schema"], "moana.policy.v2")
        self.assertFalse(policy["deployment_state"]["dispatch_enabled"])
        self.assertFalse(policy["deployment_state"]["worker_claim_authorized"])
        self.assertFalse(policy["deployment_state"]["operator_approval"])
        plan = plan_dispatch([], policy)
        self.assertEqual(plan["reason"], "dispatch_disabled")
        self.assertEqual(plan["assignments"], [])

    def test_adapter_maps_private_route_and_resource_limits(self):
        policy = adapt_policy_v1_to_v2(
            LIVE_V1,
            operator_approval=True,
            max_parallel_workers_initial=1,
            max_parallel_workers_active=2,
            max_parallel_workers_absolute=4,
        )
        self.assertTrue(policy["admission"]["require_private_route"])
        self.assertTrue(policy["admission"]["require_same_vpc"])
        self.assertEqual(policy["admission"]["max_io_psi_some_avg10_percent"], 10.0)
        self.assertEqual(policy["admission"]["min_free_scratch_gib"], 32.0)
        self.assertEqual(policy["transport"]["max_metadata_sync_bytes"], 65536)
        self.assertEqual(policy["worker_pool"]["max_cpu_slots_per_worker"], 1)
        self.assertEqual(policy["worker_pool"]["max_io_slots_per_worker"], 1)
        self.assertEqual(policy["control_plane"]["max_parallel_workers_absolute"], 4)

    def test_missing_required_field_is_rejected(self):
        source = dict(LIVE_V1)
        source.pop("max_io_psi_some_avg10")
        with self.assertRaisesRegex(ValueError, "max_io_psi_some_avg10"):
            adapt_policy_v1_to_v2(source)

    def test_wrong_policy_version_is_rejected(self):
        source = dict(LIVE_V1)
        source["policy_version"] = "1"
        with self.assertRaisesRegex(ValueError, "policy_version"):
            adapt_policy_v1_to_v2(source)

    def test_boolean_is_not_accepted_as_numeric_threshold(self):
        source = dict(LIVE_V1)
        source["max_load_per_cpu"] = True
        with self.assertRaisesRegex(ValueError, "max_load_per_cpu"):
            adapt_policy_v1_to_v2(source)

    def test_invalid_parallel_caps_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "initial parallel cap"):
            adapt_policy_v1_to_v2(
                LIVE_V1,
                max_parallel_workers_initial=3,
                max_parallel_workers_active=2,
            )
        with self.assertRaisesRegex(ValueError, "absolute cap"):
            adapt_policy_v1_to_v2(
                LIVE_V1,
                max_parallel_workers_initial=1,
                max_parallel_workers_active=3,
                max_parallel_workers_absolute=2,
            )

    def test_stale_telemetry_window_must_be_finite(self):
        with self.assertRaisesRegex(ValueError, "max_telemetry_age_seconds"):
            adapt_policy_v1_to_v2(LIVE_V1, max_telemetry_age_seconds=float("inf"))


if __name__ == "__main__":
    unittest.main()
