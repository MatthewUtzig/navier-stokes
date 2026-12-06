import hashlib
import json
import unittest
from pathlib import Path

from moana_admission import evaluate_worker, plan_dispatch


POLICY_PATH = Path(__file__).with_name("moana-kernel-policy.example.json")
POLICY = json.loads(POLICY_PATH.read_text())
DEFAULT_ROLE_MAP = {f"w{i}": "conditional_compute" for i in range(1, 5)}


def role_map_digest(role_map):
    canonical = json.dumps(role_map, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


DEFAULT_ROLE_MAP_DIGEST = role_map_digest(DEFAULT_ROLE_MAP)


def ready_worker(
    worker_id="w1",
    load=0.25,
    role="conditional_compute",
    role_digest=DEFAULT_ROLE_MAP_DIGEST,
):
    return {
        "worker_id": worker_id,
        "registered": True,
        "worker_key_fingerprint_sha256": "a" * 64,
        "worker_key_pinned": True,
        "role": role,
        "role_attestation_signature_valid": True,
        "role_attestation_worker_id": worker_id,
        "role_attestation_role": role,
        "role_attestation_key_fingerprint_sha256": "a" * 64,
        "role_map_digest_sha256": role_digest,
        "revoked": False,
        "heartbeat_signature_valid": True,
        "heartbeat_worker_id": worker_id,
        "heartbeat_key_fingerprint_sha256": "a" * 64,
        "heartbeat_age_seconds": 5,
        "private_application_handshake": True,
        "transfer_cost_path_verified": True,
        "same_availability_zone": True,
        "availability_zone": "us-east-2b",
        "public_route_used": False,
        "vpc_id": "vpc-test",
        "instance_type": "m8gd.24xlarge",
        "vcpu_count": 96,
        "architecture": "aarch64",
        "scratch_mount_ready": True,
        "scratch_free_gib": 64,
        "workspace_mount_ready": True,
        "workspace_free_gib": 256,
        "worker_service_active": True,
        "load1_per_vcpu": load,
        "available_memory_gib": 64,
        "cpu_psi_some_avg10_percent": 1.0,
        "io_psi_some_avg10_percent": 0.5,
        "io_psi_full_avg10_percent": 0.1,
        "active_jobs": 0,
        "cpu_slots_available": 1,
        "plugin_abi_compatible": True,
        "kernel_sha256_verified": True,
    }


class MoanaAdmissionTests(unittest.TestCase):
    def policy_enabled(self, worker_roles=None, complete_roster=False):
        policy = json.loads(json.dumps(POLICY))
        policy["deployment_state"]["dispatch_enabled"] = True
        policy["deployment_state"]["operator_approval"] = True
        policy["transport"]["hub_vpc_id"] = "vpc-test"
        policy["transport"]["hub_availability_zone"] = "us-east-2b"
        policy["worker_pool"]["pinned_worker_roles"] = dict(
            DEFAULT_ROLE_MAP if worker_roles is None else worker_roles
        )
        policy["worker_pool"]["require_complete_role_roster"] = complete_roster
        return policy

    def test_empty_example_role_map_fails_closed(self):
        decision = evaluate_worker(ready_worker(), POLICY)
        self.assertFalse(decision["admitted"])
        self.assertIn("pinned_worker_role_map_missing_or_invalid", decision["blockers"])

    def test_ready_worker_is_admitted(self):
        decision = evaluate_worker(ready_worker(), self.policy_enabled())
        self.assertTrue(decision["admitted"], decision["blockers"])

    def test_current_unregistered_worker_fails_closed(self):
        worker = ready_worker()
        worker.update({
            "registered": False,
            "private_application_handshake": False,
            "transfer_cost_path_verified": False,
        })
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_not_authenticated_registered", decision["blockers"])
        self.assertIn("private_application_handshake_not_verified", decision["blockers"])
        self.assertIn("transfer_cost_path_not_verified", decision["blockers"])

    def test_load_memory_and_psi_limits_are_enforced(self):
        worker = ready_worker(load=0.9)
        worker["available_memory_gib"] = 4
        worker["cpu_psi_some_avg10_percent"] = 15
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("load_average_per_vcpu_over_limit", decision["blockers"])
        self.assertIn("available_memory_below_minimum", decision["blockers"])
        self.assertIn("cpu_pressure_over_limit", decision["blockers"])

    def test_missing_telemetry_fails_closed(self):
        worker = ready_worker()
        for key in (
            "load1_per_vcpu",
            "available_memory_gib",
            "cpu_psi_some_avg10_percent",
            "io_psi_some_avg10_percent",
            "io_psi_full_avg10_percent",
            "workspace_free_gib",
        ):
            worker.pop(key)
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("load_average_telemetry_missing", decision["blockers"])
        self.assertIn("available_memory_telemetry_missing", decision["blockers"])
        self.assertIn("cpu_pressure_telemetry_missing", decision["blockers"])
        self.assertIn("io_pressure_telemetry_missing", decision["blockers"])
        self.assertIn("io_full_pressure_telemetry_missing", decision["blockers"])
        self.assertIn("workspace_space_telemetry_missing", decision["blockers"])

    def test_io_pressure_is_enforced(self):
        worker = ready_worker()
        worker["io_psi_some_avg10_percent"] = 15
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("io_pressure_over_limit", decision["blockers"])

    def test_io_full_pressure_is_enforced(self):
        worker = ready_worker()
        worker["io_psi_full_avg10_percent"] = 15
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("io_full_pressure_over_limit", decision["blockers"])

    def test_workspace_capacity_is_required_and_bounded(self):
        worker = ready_worker()
        worker["workspace_mount_ready"] = False
        worker["workspace_free_gib"] = 16
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("workspace_mount_not_verified", decision["blockers"])
        self.assertIn("workspace_space_below_minimum", decision["blockers"])

        worker = ready_worker()
        worker.pop("workspace_free_gib")
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("workspace_space_telemetry_missing", decision["blockers"])

    def test_nonfinite_and_negative_resource_telemetry_fails_closed(self):
        cases = (
            ("load1_per_vcpu", float("nan"), "load_average_telemetry_invalid"),
            ("load1_per_vcpu", float("inf"), "load_average_telemetry_invalid"),
            ("load1_per_vcpu", -0.1, "load_average_telemetry_invalid"),
            ("available_memory_gib", float("nan"), "available_memory_telemetry_invalid"),
            ("available_memory_gib", -1, "available_memory_telemetry_invalid"),
            ("cpu_psi_some_avg10_percent", float("inf"), "cpu_pressure_telemetry_invalid"),
            ("cpu_psi_some_avg10_percent", 101, "cpu_pressure_telemetry_invalid"),
            ("io_psi_some_avg10_percent", float("nan"), "io_pressure_telemetry_invalid"),
            ("io_psi_some_avg10_percent", -1, "io_pressure_telemetry_invalid"),
            ("io_psi_full_avg10_percent", 101, "io_full_pressure_telemetry_invalid"),
            ("workspace_free_gib", float("inf"), "workspace_space_telemetry_invalid"),
            ("workspace_free_gib", -1, "workspace_space_telemetry_invalid"),
            ("workspace_free_gib", 10**1000, "workspace_space_telemetry_invalid"),
            ("cpu_psi_some_avg10_percent", True, "cpu_pressure_telemetry_invalid"),
        )
        for key, value, blocker in cases:
            with self.subTest(key=key, value=value):
                worker = ready_worker()
                worker[key] = value
                decision = evaluate_worker(worker, self.policy_enabled())
                self.assertFalse(decision["admitted"])
                self.assertIn(blocker, decision["blockers"])

    def test_invalid_resource_policy_fails_closed(self):
        cases = (
            ("max_load1_per_vcpu", float("nan"), "load_average_policy_invalid"),
            ("min_available_memory_gib", -1, "available_memory_policy_invalid"),
            ("max_cpu_psi_some_avg10_percent", 101, "cpu_pressure_policy_invalid"),
            ("max_io_psi_some_avg10_percent", float("inf"), "io_pressure_policy_invalid"),
            ("max_io_psi_full_avg10_percent", -1, "io_full_pressure_policy_invalid"),
            ("min_workspace_free_gib", float("nan"), "workspace_space_policy_invalid"),
        )
        for key, value, blocker in cases:
            with self.subTest(key=key, value=value):
                policy = self.policy_enabled()
                policy["admission"][key] = value
                decision = evaluate_worker(ready_worker(), policy)
                self.assertFalse(decision["admitted"])
                self.assertIn(blocker, decision["blockers"])

    def test_negative_job_and_cpu_slot_counts_fail_closed(self):
        worker = ready_worker()
        worker["active_jobs"] = -1
        worker["cpu_slots_available"] = -1
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("active_job_count_invalid", decision["blockers"])
        self.assertIn("cpu_slot_telemetry_invalid", decision["blockers"])

    def test_public_route_is_rejected(self):
        worker = ready_worker()
        worker["public_route_used"] = True
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("public_route_not_excluded", decision["blockers"])

    def test_missing_hub_vpc_identity_fails_closed(self):
        policy = self.policy_enabled()
        policy["transport"]["hub_vpc_id"] = None
        decision = evaluate_worker(ready_worker(), policy)
        self.assertFalse(decision["admitted"])
        self.assertIn("hub_vpc_identity_missing", decision["blockers"])

    def test_missing_or_mismatched_worker_vpc_fails_closed(self):
        worker = ready_worker()
        worker.pop("vpc_id")
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("worker_vpc_identity_missing", decision["blockers"])

        worker = ready_worker()
        worker["vpc_id"] = "vpc-other"
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("vpc_id_mismatch", decision["blockers"])

    def test_non_24xlarge_candidates_are_rejected(self):
        for instance_type in ("r8gd.16xlarge", "i4g.16xlarge"):
            worker = ready_worker()
            worker["instance_type"] = instance_type
            worker["vcpu_count"] = 64
            decision = evaluate_worker(worker, self.policy_enabled())
            self.assertFalse(decision["admitted"])
            self.assertIn("instance_type_mismatch", decision["blockers"])
            self.assertIn("vcpu_count_mismatch", decision["blockers"])

    def test_missing_hardware_telemetry_fails_closed(self):
        worker = ready_worker()
        for key in ("instance_type", "vcpu_count", "architecture"):
            worker.pop(key)
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("instance_type_telemetry_missing", decision["blockers"])
        self.assertIn("vcpu_count_telemetry_missing", decision["blockers"])
        self.assertIn("architecture_telemetry_missing", decision["blockers"])

    def test_wrong_architecture_is_rejected(self):
        worker = ready_worker()
        worker["architecture"] = "x86_64"
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("architecture_mismatch", decision["blockers"])

    def test_scratch_mount_and_worker_service_are_required(self):
        worker = ready_worker()
        worker["scratch_mount_ready"] = False
        worker["worker_service_active"] = False
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("scratch_mount_not_verified", decision["blockers"])
        self.assertIn("worker_service_not_active", decision["blockers"])

    def test_dispatch_disabled_returns_no_assignments(self):
        workers = [ready_worker("w1"), ready_worker("w2")]
        plan = plan_dispatch(workers, POLICY)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "dispatch_disabled")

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

    def test_four_worker_scale_up_requires_explicit_policy_change(self):
        policy = self.policy_enabled()
        policy["control_plane"]["max_parallel_workers_active"] = 4
        workers = [ready_worker(f"w{i}", load=i / 10) for i in range(1, 5)]
        plan = plan_dispatch(workers, policy)
        self.assertEqual(plan["assignments"], ["w1", "w2", "w3", "w4"])
        self.assertEqual(plan["parallel_cap"], 4)

    def test_dispatch_requires_operator_approval(self):
        policy = json.loads(json.dumps(POLICY))
        policy["deployment_state"]["dispatch_enabled"] = True
        policy["deployment_state"]["operator_approval"] = False
        policy["transport"]["hub_vpc_id"] = "vpc-test"
        plan = plan_dispatch([ready_worker()], policy)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "operator_approval_required")


    def test_missing_or_stale_signed_heartbeat_fails_closed(self):
        worker = ready_worker()
        worker["heartbeat_signature_valid"] = False
        worker["heartbeat_age_seconds"] = 120
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_heartbeat_signature_not_verified", decision["blockers"])
        self.assertIn("worker_heartbeat_stale", decision["blockers"])

        worker = ready_worker()
        worker.pop("heartbeat_age_seconds")
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertIn("worker_heartbeat_age_missing_or_invalid", decision["blockers"])

    def test_heartbeat_identity_and_key_binding_are_enforced(self):
        worker = ready_worker()
        worker["heartbeat_worker_id"] = "different-worker"
        worker["heartbeat_key_fingerprint_sha256"] = "b" * 64
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_heartbeat_identity_mismatch", decision["blockers"])
        self.assertIn("worker_heartbeat_key_mismatch", decision["blockers"])

    def test_unpinned_or_revoked_worker_is_rejected(self):
        worker = ready_worker()
        worker["worker_key_pinned"] = False
        worker["revoked"] = True
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_key_not_pinned", decision["blockers"])
        self.assertIn("worker_revocation_state_unverified_or_revoked", decision["blockers"])

    def test_scratch_capacity_is_required_and_bounded(self):
        worker = ready_worker()
        worker.pop("scratch_free_gib")
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("scratch_space_telemetry_missing", decision["blockers"])

        worker = ready_worker()
        worker["scratch_free_gib"] = 24
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("scratch_space_below_minimum", decision["blockers"])


    def test_invalid_worker_id_and_nonfinite_telemetry_fail_closed(self):
        worker = ready_worker()
        worker["worker_id"] = ""
        worker["heartbeat_worker_id"] = ""
        worker["heartbeat_age_seconds"] = float("nan")
        worker["scratch_free_gib"] = float("nan")
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_id_missing_or_invalid", decision["blockers"])
        self.assertIn("worker_heartbeat_age_missing_or_invalid", decision["blockers"])
        self.assertIn("scratch_space_telemetry_missing", decision["blockers"])

    def test_invalid_pinned_key_fingerprint_fails_closed(self):
        worker = ready_worker()
        worker["worker_key_fingerprint_sha256"] = "x" * 64
        worker["heartbeat_key_fingerprint_sha256"] = "x" * 64
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_key_fingerprint_missing_or_invalid", decision["blockers"])

    def test_role_attestation_and_role_map_digest_are_required(self):
        worker = ready_worker()
        worker["role_attestation_signature_valid"] = False
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_role_attestation_not_verified", decision["blockers"])

        worker = ready_worker()
        worker["role_map_digest_sha256"] = "0" * 64
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_role_map_digest_mismatch", decision["blockers"])

    def test_worker_id_must_be_in_pinned_role_map(self):
        role_map = {"w1": "conditional_compute"}
        worker = ready_worker("w2", role_digest=role_map_digest(role_map))
        decision = evaluate_worker(worker, self.policy_enabled(role_map))
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_id_not_in_pinned_role_map", decision["blockers"])

    def test_incomplete_or_duplicated_four_role_roster_fails_closed(self):
        incomplete = {"x24-01": "conditional_compute"}
        incomplete_policy = self.policy_enabled(
            incomplete, complete_roster=True
        )
        digest = role_map_digest(incomplete)
        worker = ready_worker(
            "x24-01", role="conditional_compute", role_digest=digest
        )
        plan = plan_dispatch([worker], incomplete_policy, task_class="compute")
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "pinned_role_roster_incomplete_or_duplicated")

        duplicated = {
            "x24-01": "conditional_compute",
            "x24-02": "conditional_compute",
            "x24-i8g": "repository_observation",
            "x24-original": "control_plane_witness",
        }
        duplicated_policy = self.policy_enabled(
            duplicated, complete_roster=True
        )
        duplicate_digest = role_map_digest(duplicated)
        duplicate_workers = [
            ready_worker(worker_id, role=role, role_digest=duplicate_digest)
            for worker_id, role in duplicated.items()
        ]
        plan = plan_dispatch(
            duplicate_workers, duplicated_policy, task_class="compute"
        )
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "pinned_role_roster_incomplete_or_duplicated")

    def test_role_scoped_dispatch_respects_pinned_four_x24_roster(self):
        role_map = {
            "x24-01": "conditional_compute",
            "x24-02": "observer_only",
            "x24-i8g": "repository_observation",
            "x24-original": "control_plane_witness",
        }
        digest = role_map_digest(role_map)
        policy = self.policy_enabled(role_map, complete_roster=True)
        workers = [
            ready_worker(worker_id, role=role, role_digest=digest)
            for worker_id, role in role_map.items()
        ]

        compute = plan_dispatch(workers, policy, task_class="compute")
        self.assertEqual(compute["assignments"], ["x24-01"])

        observer = plan_dispatch(workers, policy, task_class="observe")
        self.assertEqual(observer["assignments"], ["x24-02"])

        repository = plan_dispatch(workers, policy, task_class="repository_observation")
        self.assertEqual(repository["assignments"], ["x24-i8g"])

        witness = plan_dispatch(workers, policy, task_class="control_plane_witness")
        self.assertEqual(witness["assignments"], ["x24-original"])

    def test_availability_zone_identity_must_match(self):
        policy = self.policy_enabled()
        worker = ready_worker()
        worker["availability_zone"] = "us-east-2a"
        decision = evaluate_worker(worker, policy)
        self.assertFalse(decision["admitted"])
        self.assertIn("availability_zone_mismatch", decision["blockers"])

        policy = self.policy_enabled()
        policy["transport"]["hub_availability_zone"] = None
        decision = evaluate_worker(ready_worker(), policy)
        self.assertFalse(decision["admitted"])
        self.assertIn("hub_availability_zone_missing", decision["blockers"])

        worker = ready_worker()
        worker.pop("availability_zone")
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_availability_zone_missing", decision["blockers"])

    def test_exact_live_worker_roster_fails_closed_on_missing_or_extra_worker(self):
        role_map = {
            "x24-01": "conditional_compute",
            "x24-02": "observer_only",
            "x24-i8g": "repository_observation",
            "x24-original": "control_plane_witness",
        }
        digest = role_map_digest(role_map)
        policy = self.policy_enabled(role_map, complete_roster=True)
        workers = [
            ready_worker(worker_id, role=role, role_digest=digest)
            for worker_id, role in role_map.items()
        ]

        missing = plan_dispatch(workers[:-1], policy, task_class="compute")
        self.assertEqual(missing["assignments"], [])
        self.assertEqual(missing["reason"], "live_worker_roster_incomplete_or_mismatch")
        self.assertEqual(missing["missing_worker_ids"], ["x24-original"])

        extra_workers = workers + [
            ready_worker("x24-rogue", role="conditional_compute", role_digest=digest)
        ]
        extra = plan_dispatch(extra_workers, policy, task_class="compute")
        self.assertEqual(extra["assignments"], [])
        self.assertEqual(extra["reason"], "live_worker_roster_incomplete_or_mismatch")
        self.assertEqual(extra["unexpected_worker_ids"], ["x24-rogue"])

    def test_unknown_task_class_fails_closed(self):
        plan = plan_dispatch(
            [ready_worker()], self.policy_enabled(), task_class="unrecognized"
        )
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "task_role_not_supported")


if __name__ == "__main__":
    unittest.main()
