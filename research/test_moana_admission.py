import json
import math
import unittest
from pathlib import Path

from moana_admission import (
    evaluate_worker,
    plan_dispatch,
    plan_fleet_dispatch,
    validate_fleet_topology,
)


POLICY_PATH = Path(__file__).with_name("moana-kernel-policy.example.json")
POLICY = json.loads(POLICY_PATH.read_text())


def ready_worker(worker_id="w1", load=0.25):
    return {
        "worker_id": worker_id,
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


def ready_coordinator():
    return {
        "worker_id": "canonical-x48",
        "role": "x48-coordinator",
        "registered": True,
        "identity_attestation_verified": True,
        "signed_heartbeat_verified": True,
        "private_application_handshake": True,
        "x48_x24_private_route_verified": True,
        "transfer_cost_path_verified": True,
        "public_nat_fallback_excluded": True,
        "public_route_used": False,
        "vpc_id": "vpc-x48",
    }


def ready_fleet_workers():
    workers = []
    for index in range(1, 5):
        worker = ready_worker(f"canonical-x24-{index:02d}", load=index / 10)
        worker.update({
            "role": "x24-worker",
            "architecture": "aarch64",
            "vpc_id": "vpc-x24",
            "x24_mesh_route_verified": True,
            "x48_x24_private_route_verified": True,
            "public_nat_fallback_excluded": True,
        })
        workers.append(worker)
    return workers


class MoanaAdmissionTests(unittest.TestCase):
    def policy_enabled(self):
        policy = json.loads(json.dumps(POLICY))
        policy["deployment_state"]["dispatch_enabled"] = True
        policy["deployment_state"]["operator_approval"] = True
        return policy

    def fleet_policy_enabled(self):
        policy = self.policy_enabled()
        policy["topology"] = {
            "coordinator_id": "canonical-x48",
            "coordinator_role": "x48-coordinator",
            "worker_role": "x24-worker",
            "worker_architecture": "aarch64",
            "required_worker_count": 4,
            "required_worker_ids": [
                "canonical-x24-01",
                "canonical-x24-02",
                "canonical-x24-03",
                "canonical-x24-04",
            ],
            "roster_attestation_verified": True,
            "require_same_worker_vpc": True,
            "require_coordinator_separate_vpc": True,
            "require_x24_mesh_route": True,
            "require_x48_private_route": True,
            "require_public_nat_fallback_excluded": True,
        }
        return policy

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

    def test_negative_active_jobs_are_rejected(self):
        worker = ready_worker()
        worker["active_jobs"] = -1
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("active_job_count_missing_or_invalid", decision["blockers"])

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
        workers = [ready_worker("w1"), ready_worker("w1")]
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


    def test_example_policy_keeps_four_x24_dispatch_fail_closed(self):
        plan = plan_fleet_dispatch(ready_coordinator(), ready_fleet_workers(), POLICY)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "topology_blocked")
        self.assertIn("canonical_worker_roster_unverified", plan["topology"]["blockers"])
        self.assertIn("worker_roster_attestation_not_verified", plan["topology"]["blockers"])

    def test_validate_fleet_topology_returns_attested_roster_summary(self):
        result = validate_fleet_topology(
            ready_coordinator(), ready_fleet_workers(), self.fleet_policy_enabled()
        )
        self.assertTrue(result["verified"], result["blockers"])
        self.assertEqual(result["coordinator_vpc_id"], "vpc-x48")
        self.assertEqual(result["worker_vpc_ids"], ["vpc-x24"])
        self.assertEqual(
            result["worker_ids"],
            [
                "canonical-x24-01",
                "canonical-x24-02",
                "canonical-x24-03",
                "canonical-x24-04",
            ],
        )

    def test_four_attested_x24_workers_pass_topology_gate_but_initial_cap_two(self):
        plan = plan_fleet_dispatch(
            ready_coordinator(), ready_fleet_workers(), self.fleet_policy_enabled()
        )
        self.assertTrue(plan["topology"]["verified"], plan["topology"]["blockers"])
        self.assertEqual(len(plan["eligible"]), 4)
        self.assertEqual(
            plan["assignments"],
            ["canonical-x24-01", "canonical-x24-02"],
        )
        self.assertEqual(plan["parallel_cap"], 2)

    def test_missing_fourth_canonical_worker_blocks_dispatch(self):
        plan = plan_fleet_dispatch(
            ready_coordinator(), ready_fleet_workers()[:3], self.fleet_policy_enabled()
        )
        self.assertEqual(plan["assignments"], [])
        self.assertIn("worker_roster_incomplete", plan["topology"]["blockers"])
        self.assertIn("canonical_worker_identity_missing", plan["topology"]["blockers"])

    def test_unverified_host_alias_cannot_replace_canonical_fourth_worker(self):
        workers = ready_fleet_workers()
        extra = ready_worker("ip-10-75-48-125", load=0.4)
        extra.update({
            "role": "x24-worker",
            "architecture": "aarch64",
            "vpc_id": "vpc-x24",
            "x24_mesh_route_verified": True,
            "x48_x24_private_route_verified": True,
            "public_nat_fallback_excluded": True,
        })
        workers[-1] = extra
        plan = plan_fleet_dispatch(
            ready_coordinator(), workers, self.fleet_policy_enabled()
        )
        self.assertEqual(plan["assignments"], [])
        self.assertIn("unexpected_worker_identity", plan["topology"]["blockers"])
        self.assertIn("canonical_worker_identity_missing", plan["topology"]["blockers"])

    def test_x24_workers_must_share_one_vpc(self):
        workers = ready_fleet_workers()
        workers[-1]["vpc_id"] = "vpc-other"
        plan = plan_fleet_dispatch(
            ready_coordinator(), workers, self.fleet_policy_enabled()
        )
        self.assertIn("x24_workers_not_in_same_vpc", plan["topology"]["blockers"])
        self.assertEqual(plan["assignments"], [])

    def test_x48_coordinator_must_be_in_separate_vpc(self):
        coordinator = ready_coordinator()
        coordinator["vpc_id"] = "vpc-x24"
        plan = plan_fleet_dispatch(
            coordinator, ready_fleet_workers(), self.fleet_policy_enabled()
        )
        self.assertIn("coordinator_worker_vpc_not_separated", plan["topology"]["blockers"])
        self.assertEqual(plan["assignments"], [])

    def test_private_routes_and_no_public_nat_fallback_are_required(self):
        workers = ready_fleet_workers()
        workers[0]["x24_mesh_route_verified"] = False
        workers[1]["x48_x24_private_route_verified"] = False
        workers[2]["public_nat_fallback_excluded"] = False
        plan = plan_fleet_dispatch(
            ready_coordinator(), workers, self.fleet_policy_enabled()
        )
        self.assertIn("x24_mesh_route_not_verified", plan["topology"]["blockers"])
        self.assertIn("x48_x24_private_route_not_verified", plan["topology"]["blockers"])
        self.assertIn("public_nat_fallback_not_excluded", plan["topology"]["blockers"])
        self.assertEqual(plan["assignments"], [])

    def test_coordinator_identity_and_role_are_pinned(self):
        coordinator = ready_coordinator()
        coordinator["worker_id"] = "unverified-alias"
        coordinator["role"] = "x24-worker"
        plan = plan_fleet_dispatch(
            coordinator, ready_fleet_workers(), self.fleet_policy_enabled()
        )
        self.assertIn("coordinator_identity_mismatch", plan["topology"]["blockers"])
        self.assertIn("coordinator_role_mismatch", plan["topology"]["blockers"])
        self.assertEqual(plan["assignments"], [])

    def test_worker_role_and_architecture_are_pinned(self):
        workers = ready_fleet_workers()
        workers[0]["role"] = "coordinator"
        workers[1]["architecture"] = "x86_64"
        plan = plan_fleet_dispatch(
            ready_coordinator(), workers, self.fleet_policy_enabled()
        )
        self.assertIn("worker_role_mismatch", plan["topology"]["blockers"])
        self.assertIn("worker_architecture_mismatch", plan["topology"]["blockers"])
        self.assertEqual(plan["assignments"], [])

    def test_roster_attestation_is_mandatory(self):
        policy = self.fleet_policy_enabled()
        policy["topology"]["roster_attestation_verified"] = False
        plan = plan_fleet_dispatch(ready_coordinator(), ready_fleet_workers(), policy)
        self.assertIn("worker_roster_attestation_not_verified", plan["topology"]["blockers"])
        self.assertEqual(plan["assignments"], [])

    def test_topology_safety_gates_cannot_be_disabled(self):
        for field in (
            "require_same_worker_vpc",
            "require_coordinator_separate_vpc",
            "require_x24_mesh_route",
            "require_x48_private_route",
            "require_public_nat_fallback_excluded",
        ):
            with self.subTest(field=field):
                policy = self.fleet_policy_enabled()
                policy["topology"][field] = False
                plan = plan_fleet_dispatch(
                    ready_coordinator(), ready_fleet_workers(), policy
                )
                self.assertIn(
                    f"topology_requirement_not_enabled:{field}",
                    plan["topology"]["blockers"],
                )
                self.assertEqual(plan["assignments"], [])


if __name__ == "__main__":
    unittest.main()
