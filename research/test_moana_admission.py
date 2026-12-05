import json
import math
import unittest
from pathlib import Path

from moana_admission import evaluate_worker, plan_dispatch


POLICY_PATH = Path(__file__).with_name("moana-kernel-policy.example.json")
POLICY = json.loads(POLICY_PATH.read_text())


def ready_worker(worker_id="x24-01", load=0.25, role="conditional-compute"):
    return {
        "worker_id": worker_id,
        "role": role,
        "registered": True,
        "identity_attestation_verified": True,
        "signed_heartbeat_verified": True,
        "private_route_verified": True,
        "private_application_handshake": True,
        "transfer_cost_path_verified": True,
        "same_availability_zone": True,
        "public_route_used": False,
        "scratch_mount_verified": True,
        "load1_per_vcpu": load,
        "available_memory_gib": 64,
        "scratch_free_gib": 128,
        "cpu_psi_some_avg10_percent": 1.0,
        "io_psi_some_avg10_percent": 1.0,
        "io_psi_full_avg10_percent": 0.1,
        "d_state_processes": 0,
        "telemetry_age_seconds": 2.0,
        "heartbeat_age_seconds": 1.0,
        "active_jobs": 0,
        "cpu_slots_available": 1,
        "plugin_abi_compatible": True,
        "kernel_sha256_verified": True,
    }


class MoanaAdmissionTests(unittest.TestCase):
    def policy_enabled(self):
        policy = json.loads(json.dumps(POLICY))
        policy["deployment_state"]["dispatch_enabled"] = True
        policy["deployment_state"]["operator_approval"] = True
        return policy

    def test_example_policy_has_exact_pinned_four_x24_roles(self):
        self.assertEqual(
            POLICY["worker_pool"]["worker_roster"],
            {
                "x24-01": "conditional-compute",
                "x24-02": "observer-only",
                "x24-i8g": "repository-observation",
                "x24-original": "control-plane-witness",
            },
        )
        self.assertEqual(
            POLICY["worker_pool"]["auxiliary_nodes"],
            {"lanai2": "auxiliary-coordinator-compute"},
        )
        self.assertEqual(
            POLICY["worker_pool"]["control_plane_aliases"],
            {"sparking-x24-spares": "x24-original"},
        )
        self.assertEqual(POLICY["control_plane"]["max_parallel_workers_initial"], 1)
        self.assertEqual(POLICY["control_plane"]["max_parallel_workers_active"], 1)
        self.assertEqual(POLICY["control_plane"]["max_parallel_workers_absolute"], 1)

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

    def test_load_memory_and_cpu_psi_limits_are_enforced(self):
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
            "d_state_processes",
            "scratch_free_gib",
            "telemetry_age_seconds",
            "heartbeat_age_seconds",
        ):
            worker.pop(key)
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("load_average_telemetry_missing", decision["blockers"])
        self.assertIn("available_memory_telemetry_missing", decision["blockers"])
        self.assertIn("cpu_pressure_telemetry_missing", decision["blockers"])
        self.assertIn("io_pressure_telemetry_missing", decision["blockers"])
        self.assertIn("scratch_capacity_telemetry_missing", decision["blockers"])
        self.assertIn("telemetry_freshness_missing", decision["blockers"])
        self.assertIn("heartbeat_freshness_missing", decision["blockers"])

    def test_io_pressure_and_scratch_limits_are_enforced(self):
        worker = ready_worker()
        worker["io_psi_some_avg10_percent"] = 12
        worker["scratch_free_gib"] = 8
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("io_pressure_over_limit", decision["blockers"])
        self.assertIn("scratch_capacity_below_minimum", decision["blockers"])

    def test_full_io_pressure_and_d_state_limits_are_enforced(self):
        worker = ready_worker()
        worker["io_psi_full_avg10_percent"] = 6
        worker["d_state_processes"] = 3
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("io_full_pressure_over_limit", decision["blockers"])
        self.assertIn("d_state_processes_over_limit", decision["blockers"])

    def test_large_integer_telemetry_fails_closed_without_overflow(self):
        worker = ready_worker()
        worker["load1_per_vcpu"] = 10 ** 10000
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("load_average_per_vcpu_over_limit", decision["blockers"])

    def test_persistent_scratch_mount_is_required(self):
        worker = ready_worker()
        worker["scratch_mount_verified"] = False
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("persistent_scratch_mount_not_verified", decision["blockers"])

    def test_stale_telemetry_and_heartbeat_are_rejected(self):
        worker = ready_worker()
        worker["telemetry_age_seconds"] = 31
        worker["heartbeat_age_seconds"] = 31
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("telemetry_stale", decision["blockers"])
        self.assertIn("heartbeat_stale", decision["blockers"])

    def test_identity_attestation_and_signed_heartbeat_are_required(self):
        worker = ready_worker()
        worker["identity_attestation_verified"] = False
        worker["signed_heartbeat_verified"] = False
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_identity_attestation_not_verified", decision["blockers"])
        self.assertIn("signed_heartbeat_not_verified", decision["blockers"])

    def test_private_route_is_required(self):
        worker = ready_worker()
        worker["private_route_verified"] = False
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("private_route_not_verified", decision["blockers"])

    def test_public_route_is_rejected(self):
        worker = ready_worker()
        worker["public_route_used"] = True
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("public_route_not_excluded", decision["blockers"])

    def test_nonfinite_resource_telemetry_fails_closed(self):
        for field, value, blocker in (
            ("load1_per_vcpu", math.nan, "load_average_telemetry_missing"),
            ("available_memory_gib", math.inf, "available_memory_telemetry_missing"),
            ("io_psi_some_avg10_percent", math.nan, "io_pressure_telemetry_missing"),
        ):
            with self.subTest(field=field):
                worker = ready_worker()
                worker[field] = value
                decision = evaluate_worker(worker, self.policy_enabled())
                self.assertFalse(decision["admitted"])
                self.assertIn(blocker, decision["blockers"])

    def test_invalid_policy_threshold_fails_closed(self):
        policy = self.policy_enabled()
        del policy["admission"]["max_io_psi_some_avg10_percent"]
        decision = evaluate_worker(ready_worker(), policy)
        self.assertFalse(decision["admitted"])
        self.assertIn("invalid_policy:max_io_psi_some_avg10_percent", decision["blockers"])

    def test_missing_worker_identity_fails_closed(self):
        worker = ready_worker()
        worker["worker_id"] = "  "
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_identity_missing", decision["blockers"])

    def test_unrecognized_host_alias_is_not_an_enrolled_worker(self):
        worker = ready_worker("ip-10-74-16-24")
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_identity_not_allowlisted", decision["blockers"])

    def test_malformed_worker_roster_fails_closed(self):
        for roster in ("x24-01", {"x24-01": ["compute"]}, {"x24-01": "kernel"}, {}):
            with self.subTest(roster=roster):
                policy = self.policy_enabled()
                policy["worker_pool"]["worker_roster"] = roster
                decision = evaluate_worker(ready_worker(), policy)
                self.assertFalse(decision["admitted"])
                self.assertIn("invalid_policy:worker_roster", decision["blockers"])

    def test_plan_dispatch_rejects_any_pinned_roster_drift(self):
        policy = self.policy_enabled()
        policy["worker_pool"]["worker_roster"]["lanai2"] = "conditional-compute"
        plan = plan_dispatch([ready_worker()], policy)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "pinned_worker_roster_mismatch")

    def test_role_mismatch_fails_closed(self):
        worker = ready_worker("x24-01", role="observer")
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_role_mismatch", decision["blockers"])

    def test_noncompute_signed_roles_are_never_compute_admitted(self):
        for worker_id, role in (
            ("x24-02", "observer-only"),
            ("x24-i8g", "repository-observation"),
            ("x24-original", "control-plane-witness"),
        ):
            with self.subTest(worker_id=worker_id):
                decision = evaluate_worker(ready_worker(worker_id, role=role), self.policy_enabled())
                self.assertFalse(decision["admitted"])
                self.assertIn("worker_role_not_compute", decision["blockers"])

    def test_lanai2_is_auxiliary_and_never_an_x24_worker(self):
        decision = evaluate_worker(
            ready_worker("lanai2", role="auxiliary-coordinator-compute"),
            self.policy_enabled(),
        )
        self.assertFalse(decision["admitted"])
        self.assertIn("auxiliary_node_not_x24_worker", decision["blockers"])

    def test_superseded_and_control_plane_aliases_are_not_compute_workers(self):
        for worker_id, role, blocker in (
            ("x24-coordinator-compute", "conditional-compute", "worker_identity_not_allowlisted"),
            ("sparking-x24-spares", "control-plane-witness", "control_plane_alias_not_worker_identity"),
            ("x24-original", "control-plane-witness", "worker_role_not_compute"),
        ):
            with self.subTest(worker_id=worker_id):
                decision = evaluate_worker(ready_worker(worker_id, role=role), self.policy_enabled())
                self.assertFalse(decision["admitted"])
                self.assertIn(blocker, decision["blockers"])

    def test_negative_active_jobs_are_rejected(self):
        worker = ready_worker()
        worker["active_jobs"] = -1
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("active_job_count_missing_or_invalid", decision["blockers"])

    def test_dispatch_disabled_returns_no_assignments(self):
        workers = [
            ready_worker("x24-01"),
            ready_worker("x24-02", role="observer-only"),
        ]
        plan = plan_dispatch(workers, POLICY)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "dispatch_disabled")

    def test_initial_parallel_cap_is_respected(self):
        policy = self.policy_enabled()
        workers = [
            ready_worker("x24-01", load=0.1),
            ready_worker("x24-02", load=0.2, role="observer-only"),
            ready_worker("x24-i8g", load=0.3, role="repository-observation"),
            ready_worker("x24-original", load=0.4, role="control-plane-witness"),
        ]
        plan = plan_dispatch(workers, policy)
        self.assertEqual(plan["assignments"], ["x24-01"])
        self.assertEqual(plan["eligible"], ["x24-01"])
        self.assertEqual(plan["parallel_cap"], 1)

    def test_running_jobs_reduce_available_slots(self):
        policy = self.policy_enabled()
        workers = [
            ready_worker("x24-01", load=0.1),
            ready_worker("x24-02", load=0.2, role="observer-only"),
            ready_worker("x24-i8g", load=0.3, role="repository-observation"),
            ready_worker("x24-original", load=0.4, role="control-plane-witness"),
        ]
        workers[0]["active_jobs"] = 1
        plan = plan_dispatch(workers, policy, current_running_jobs=1)
        self.assertEqual(plan["assignments"], [])

    def test_parallel_cap_never_overrides_pinned_worker_roles(self):
        policy = self.policy_enabled()
        policy["control_plane"]["max_parallel_workers_active"] = 4
        policy["control_plane"]["max_parallel_workers_absolute"] = 4
        workers = [
            ready_worker("x24-01", load=0.1),
            ready_worker("x24-02", load=0.2, role="observer-only"),
            ready_worker("x24-i8g", load=0.3, role="repository-observation"),
            ready_worker("x24-original", load=0.4, role="control-plane-witness"),
        ]
        plan = plan_dispatch(workers, policy)
        self.assertEqual(plan["assignments"], ["x24-01"])
        self.assertEqual(plan["eligible"], ["x24-01"])
        self.assertEqual(plan["parallel_cap"], 1)

    def test_dispatch_requires_operator_approval(self):
        policy = json.loads(json.dumps(POLICY))
        policy["deployment_state"]["dispatch_enabled"] = True
        policy["deployment_state"]["operator_approval"] = False
        plan = plan_dispatch([ready_worker()], policy)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "operator_approval_required")

    def test_invalid_running_job_count_fails_closed(self):
        for value in (-1, True, 1.5, "1"):
            with self.subTest(value=value):
                plan = plan_dispatch([ready_worker()], self.policy_enabled(), current_running_jobs=value)
                self.assertEqual(plan["assignments"], [])
                self.assertEqual(plan["reason"], "invalid_current_running_jobs")

    def test_invalid_worker_list_fails_closed(self):
        for workers in (None, "w1", {"worker_id": "w1"}):
            with self.subTest(workers=workers):
                plan = plan_dispatch(workers, self.policy_enabled())
                self.assertEqual(plan["assignments"], [])
                self.assertEqual(plan["reason"], "invalid_worker_list")

    def test_duplicate_worker_ids_fail_closed(self):
        workers = [ready_worker("x24-01"), ready_worker("x24-01")]
        plan = plan_dispatch(workers, self.policy_enabled())
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["eligible"], [])
        self.assertTrue(all("duplicate_worker_id" in d["blockers"] for d in plan["decisions"]))

    def test_invalid_parallel_cap_fails_closed(self):
        policy = self.policy_enabled()
        policy["control_plane"]["max_parallel_workers_active"] = -1
        plan = plan_dispatch([ready_worker()], policy)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "invalid_policy_parallel_cap")

    def test_non_boolean_dispatch_flags_fail_closed(self):
        policy = self.policy_enabled()
        policy["deployment_state"]["dispatch_enabled"] = "true"
        plan = plan_dispatch([ready_worker()], policy)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "invalid_policy_dispatch_flags")

    def test_non_boolean_public_route_policy_fails_closed(self):
        worker = ready_worker()
        worker["public_route_used"] = True
        policy = self.policy_enabled()
        policy["transport"]["allow_public_worker_hub_traffic"] = "false"
        decision = evaluate_worker(worker, policy)
        self.assertFalse(decision["admitted"])
        self.assertIn("invalid_policy:allow_public_worker_hub_traffic", decision["blockers"])
        self.assertIn("public_route_not_excluded", decision["blockers"])


if __name__ == "__main__":
    unittest.main()
