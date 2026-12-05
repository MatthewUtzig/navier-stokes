import json
import math
import unittest
from pathlib import Path

from moana_admission import evaluate_worker, plan_dispatch


POLICY_PATH = Path(__file__).with_name("moana-kernel-policy.example.json")
POLICY = json.loads(POLICY_PATH.read_text())


def ready_worker(worker_id="w1", load=0.25):
    return {
        "worker_id": worker_id,
        "canonical_worker_id": worker_id,
        "reported_worker_id": worker_id,
        "registered": True,
        "signed_heartbeat_valid": True,
        "worker_config_sha256_verified": True,
        "runtime_release_sha256_verified": True,
        "private_route_verified": True,
        "private_application_handshake": True,
        "transfer_cost_path_verified": True,
        "same_vpc": True,
        "same_availability_zone": True,
        "public_route_used": False,
        "cross_vpc_sync_used": False,
        "cross_az_sync_used": False,
        "bulk_artifact_sync_used": False,
        "metadata_sync_bytes": 1024,
        "load1_per_vcpu": load,
        "available_memory_gib": 64,
        "cpu_psi_some_avg10_percent": 1.0,
        "io_psi_some_avg10_percent": 1.0,
        "scratch_mount_verified": True,
        "free_scratch_gib": 64,
        "telemetry_age_seconds": 5,
        "d_state_processes": 0,
        "active_jobs": 0,
        "cpu_slots_available": 1,
        "io_slots_available": 1,
        "plugin_abi_compatible": True,
        "kernel_sha256_verified": True,
    }


class MoanaAdmissionTests(unittest.TestCase):
    def policy_enabled(self):
        policy = json.loads(json.dumps(POLICY))
        policy["deployment_state"]["dispatch_enabled"] = True
        policy["deployment_state"]["worker_claim_authorized"] = True
        policy["deployment_state"]["operator_approval"] = True
        return policy

    def test_ready_worker_is_admitted(self):
        decision = evaluate_worker(ready_worker(), self.policy_enabled())
        self.assertTrue(decision["admitted"], decision["blockers"])

    def test_current_unregistered_worker_fails_closed(self):
        worker = ready_worker()
        worker.update({
            "registered": False,
            "signed_heartbeat_valid": False,
            "private_application_handshake": False,
            "transfer_cost_path_verified": False,
        })
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_not_authenticated_registered", decision["blockers"])
        self.assertIn("signed_heartbeat_not_verified", decision["blockers"])
        self.assertIn("private_application_handshake_not_verified", decision["blockers"])
        self.assertIn("transfer_cost_path_not_verified", decision["blockers"])

    def test_canonical_identity_and_signed_heartbeat_are_required(self):
        worker = ready_worker()
        worker["reported_worker_id"] = "untrusted-alias"
        worker["signed_heartbeat_valid"] = False
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("canonical_worker_identity_mismatch", decision["blockers"])
        self.assertIn("signed_heartbeat_not_verified", decision["blockers"])

    def test_load_memory_and_cpu_io_pressure_limits_are_enforced(self):
        worker = ready_worker(load=0.9)
        worker["available_memory_gib"] = 4
        worker["cpu_psi_some_avg10_percent"] = 15
        worker["io_psi_some_avg10_percent"] = 15
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("load_average_per_vcpu_over_limit", decision["blockers"])
        self.assertIn("available_memory_below_minimum", decision["blockers"])
        self.assertIn("cpu_pressure_over_limit", decision["blockers"])
        self.assertIn("io_pressure_over_limit", decision["blockers"])

    def test_missing_resource_telemetry_fails_closed(self):
        worker = ready_worker()
        for key in (
            "load1_per_vcpu",
            "available_memory_gib",
            "cpu_psi_some_avg10_percent",
            "io_psi_some_avg10_percent",
            "free_scratch_gib",
            "telemetry_age_seconds",
            "active_jobs",
            "cpu_slots_available",
            "io_slots_available",
        ):
            worker.pop(key)
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        for blocker in (
            "load_average_telemetry_missing",
            "available_memory_telemetry_missing",
            "cpu_pressure_telemetry_missing",
            "io_pressure_telemetry_missing",
            "free_scratch_telemetry_missing",
            "telemetry_age_missing_or_invalid",
            "active_job_count_missing",
            "cpu_slot_telemetry_missing",
            "io_slot_telemetry_missing",
        ):
            self.assertIn(blocker, decision["blockers"])

    def test_scratch_mount_and_capacity_are_required(self):
        worker = ready_worker()
        worker["scratch_mount_verified"] = False
        worker["free_scratch_gib"] = 8
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("scratch_mount_not_verified", decision["blockers"])
        self.assertIn("free_scratch_below_minimum", decision["blockers"])

    def test_stale_telemetry_is_rejected(self):
        worker = ready_worker()
        worker["telemetry_age_seconds"] = 31
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("telemetry_stale", decision["blockers"])

    def test_same_vpc_and_private_route_are_required(self):
        worker = ready_worker()
        worker["same_vpc"] = False
        worker["private_route_verified"] = False
        worker["cross_vpc_sync_used"] = True
        worker["public_route_used"] = True
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("vpc_policy_not_met", decision["blockers"])
        self.assertIn("private_route_not_verified", decision["blockers"])
        self.assertIn("cross_vpc_sync_not_excluded", decision["blockers"])
        self.assertIn("public_route_not_excluded", decision["blockers"])

    def test_cross_az_and_bulk_artifact_sync_are_rejected(self):
        worker = ready_worker()
        worker["same_availability_zone"] = False
        worker["cross_az_sync_used"] = True
        worker["bulk_artifact_sync_used"] = True
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("availability_zone_policy_not_met", decision["blockers"])
        self.assertIn("cross_az_sync_not_excluded", decision["blockers"])
        self.assertIn("bulk_artifact_sync_not_excluded", decision["blockers"])

    def test_metadata_sync_byte_limit_is_enforced(self):
        worker = ready_worker()
        worker["metadata_sync_bytes"] = 65537
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("metadata_sync_over_limit", decision["blockers"])

    def test_d_state_optional_limit_is_enforced(self):
        worker = ready_worker()
        worker["d_state_processes"] = 5
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("d_state_processes_over_limit", decision["blockers"])

    def test_nonfinite_and_negative_telemetry_fail_closed(self):
        worker = ready_worker()
        worker["load1_per_vcpu"] = math.nan
        worker["available_memory_gib"] = -1
        worker["io_psi_some_avg10_percent"] = math.inf
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("load_average_telemetry_missing", decision["blockers"])
        self.assertIn("available_memory_telemetry_missing", decision["blockers"])
        self.assertIn("io_pressure_telemetry_missing", decision["blockers"])

    def test_missing_policy_thresholds_fail_closed(self):
        policy = self.policy_enabled()
        policy["admission"].pop("max_io_psi_some_avg10_percent")
        policy["admission"].pop("min_free_scratch_gib")
        decision = evaluate_worker(ready_worker(), policy)
        self.assertIn("io_pressure_policy_missing", decision["blockers"])
        self.assertIn("free_scratch_policy_missing", decision["blockers"])

    def test_policy_schema_fails_closed(self):
        policy = self.policy_enabled()
        policy["schema"] = "moana.policy.v1"
        decision = evaluate_worker(ready_worker(), policy)
        self.assertIn("unsupported_policy_schema", decision["blockers"])
        plan = plan_dispatch([ready_worker()], policy)
        self.assertEqual(plan["reason"], "unsupported_policy_schema")
        self.assertEqual(plan["assignments"], [])

    def test_dispatch_disabled_returns_no_assignments(self):
        workers = [ready_worker("w1"), ready_worker("w2")]
        plan = plan_dispatch(workers, POLICY)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "dispatch_disabled")

    def test_worker_claim_authorization_is_required(self):
        policy = self.policy_enabled()
        policy["deployment_state"]["worker_claim_authorized"] = False
        plan = plan_dispatch([ready_worker()], policy)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "worker_claim_not_authorized")

    def test_initial_parallel_cap_is_respected(self):
        policy = self.policy_enabled()
        workers = [ready_worker(f"w{i}", load=i / 10) for i in range(1, 5)]
        plan = plan_dispatch(workers, policy)
        self.assertEqual(plan["assignments"], ["w1", "w2"])
        self.assertEqual(plan["parallel_cap"], 2)

    def test_running_jobs_reduce_available_slots(self):
        policy = self.policy_enabled()
        workers = [ready_worker(f"w{i}", load=i / 10) for i in range(1, 5)]
        plan = plan_dispatch(workers, policy, current_running_jobs=1)
        self.assertEqual(plan["assignments"], ["w1"])

    def test_initial_cap_applies_before_scale_up(self):
        policy = self.policy_enabled()
        policy["control_plane"]["max_parallel_workers_active"] = 4
        workers = [ready_worker(f"w{i}", load=i / 10) for i in range(1, 5)]
        plan = plan_dispatch(workers, policy, current_running_jobs=0)
        self.assertEqual(plan["assignments"], ["w1", "w2"])
        self.assertEqual(plan["parallel_cap"], 2)

    def test_four_worker_scale_up_requires_explicit_policy_change(self):
        policy = self.policy_enabled()
        policy["control_plane"]["max_parallel_workers_active"] = 4
        workers = [ready_worker(f"w{i}", load=i / 10) for i in range(1, 5)]
        workers[0]["active_jobs"] = 1
        workers[1]["active_jobs"] = 1
        plan = plan_dispatch(workers, policy, current_running_jobs=2)
        self.assertEqual(plan["assignments"], ["w3", "w4"])
        self.assertEqual(plan["parallel_cap"], 4)

    def test_dispatch_requires_operator_approval(self):
        policy = json.loads(json.dumps(POLICY))
        policy["deployment_state"]["dispatch_enabled"] = True
        policy["deployment_state"]["worker_claim_authorized"] = True
        policy["deployment_state"]["operator_approval"] = False
        plan = plan_dispatch([ready_worker()], policy)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "operator_approval_required")

    def test_duplicate_canonical_worker_ids_fail_closed(self):
        policy = self.policy_enabled()
        workers = [ready_worker("same"), ready_worker("same")]
        plan = plan_dispatch(workers, policy)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "duplicate_worker_identity")

    def test_invalid_running_job_count_fails_closed(self):
        policy = self.policy_enabled()
        plan = plan_dispatch([ready_worker()], policy, current_running_jobs=-1)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "invalid_running_job_count")


if __name__ == "__main__":
    unittest.main()
