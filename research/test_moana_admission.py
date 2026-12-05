import json
import unittest
from pathlib import Path

from moana_admission import evaluate_worker, plan_dispatch


HASH_A = "a" * 64
HASH_B = "b" * 64
HASH_C = "c" * 64


def make_coordinator(**overrides):
    record = {
        "role": "x48-coordinator",
        "instance_id": "i-x48-coordinator",
        "vpc_id": "vpc-a",
        "availability_zone": "us-east-2b",
        "identity_attested": True,
        "identity_attestation_sha256": HASH_A,
        "telemetry_snapshot_sha256": HASH_C,
        "max_jobs": 1,
        "cpu_slots": 1,
        "memory_budget_gib": 8,
        "active_jobs": 0,
        "cpu_slots_available": 1,
        "load1_per_vcpu": 0.1,
        "cpu_psi_some_avg10_pct": 0.5,
        "io_psi_some_avg10_pct": 0.5,
        "io_psi_full_avg10_pct": 0.1,
        "d_state_processes": 0,
        "memory_available_gib": 256,
        "scratch_free_gib": 500,
        "root_disk_used_pct": 30,
        "telemetry_age_seconds": 3,
    }
    record.update(overrides)
    return record


def make_policy(**overrides):
    policy = {
        "dispatch_enabled": True,
        "operator_approval": True,
        "required_worker_role": "x24-compute",
        "required_worker_count": 4,
        "min_ready_workers": 4,
        "required_worker_ids": ["x24-01", "x24-02", "x24-03", "x24-04"],
        "required_worker_instances": {
            worker_id: {
                "instance_id": "i-" + worker_id,
                "vpc_id": "vpc-a",
                "availability_zone": "us-east-2b",
            }
            for worker_id in ("x24-01", "x24-02", "x24-03", "x24-04")
        },
        "max_parallel_jobs": 2,
        "max_jobs_per_worker": 1,
        "max_cpu_slots_per_worker": 2,
        "max_load1_per_vcpu": 0.5,
        "max_cpu_psi_some_avg10_pct": 5.0,
        "max_io_psi_some_avg10_pct": 5.0,
        "max_io_psi_full_avg10_pct": 5.0,
        "min_available_memory_gib": 64.0,
        "min_scratch_free_gib": 32.0,
        "max_root_disk_used_pct": 85.0,
        "max_telemetry_age_seconds": 15.0,
        "max_d_state_processes": 0,
        "require_same_availability_zone": True,
        "require_same_vpc": True,
        "allow_cross_vpc_private_sync": False,
        "allowed_network_path_kinds": ["same_vpc", "vpc_peering", "transit_gateway"],
        "allowed_cross_vpc_private_path_kinds": ["vpc_peering", "transit_gateway"],
        "max_coordinator_load1_per_vcpu": 0.5,
        "max_coordinator_cpu_psi_some_avg10_pct": 5.0,
        "max_coordinator_io_psi_some_avg10_pct": 5.0,
        "max_coordinator_io_psi_full_avg10_pct": 5.0,
        "min_coordinator_memory_available_gib": 64.0,
        "min_coordinator_scratch_free_gib": 32.0,
        "max_coordinator_root_disk_used_pct": 85.0,
        "max_coordinator_telemetry_age_seconds": 15.0,
        "max_coordinator_d_state_processes": 0,
        "coordinator": make_coordinator(),
    }
    policy.update(overrides)
    return policy


def make_worker(worker_id, **overrides):
    record = {
        "worker_id": worker_id,
        "role": "x24-compute",
        "instance_id": "i-" + worker_id,
        "vpc_id": "vpc-a",
        "availability_zone": "us-east-2b",
        "status": "ready",
        "identity_attested": True,
        "identity_attestation_sha256": HASH_A,
        "private_application_handshake": True,
        "private_route_verified": True,
        "no_nat_or_igw_data_path": True,
        "transfer_cost_path_verified": True,
        "public_route_used": False,
        "route_evidence_sha256": HASH_B,
        "telemetry_snapshot_sha256": HASH_C,
        "network_path_kind": "same_vpc",
        "telemetry_age_seconds": 5,
        "load1_per_vcpu": 0.2,
        "cpu_psi_some_avg10_pct": 0.5,
        "io_psi_some_avg10_pct": 0.5,
        "io_psi_full_avg10_pct": 0.1,
        "d_state_processes": 0,
        "memory_available_gib": 128,
        "scratch_free_gib": 200,
        "root_disk_used_pct": 40,
        "cpu_slots_available": 2,
        "active_jobs": 0,
    }
    record.update(overrides)
    return record


def four_workers(**overrides):
    return [
        make_worker("x24-01", **overrides),
        make_worker("x24-02", **overrides),
        make_worker("x24-03", **overrides),
        make_worker("x24-04", **overrides),
    ]


class MoanaAdmissionTests(unittest.TestCase):
    def test_complete_worker_receipt_is_admitted(self):
        decision = evaluate_worker(make_worker("x24-01"), make_policy())
        self.assertTrue(decision.admitted)
        self.assertEqual(decision.reasons, ())

    def test_missing_io_metric_fails_closed(self):
        worker = make_worker("x24-01")
        del worker["io_psi_full_avg10_pct"]
        decision = evaluate_worker(worker, make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("missing_or_invalid_metric:io_psi_full_avg10_pct", decision.reasons)

    def test_high_io_pressure_is_rejected(self):
        decision = evaluate_worker(make_worker("x24-01", io_psi_some_avg10_pct=7), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("limit_exceeded:io_psi_some_avg10_pct", decision.reasons)

    def test_nonzero_d_state_is_rejected(self):
        decision = evaluate_worker(make_worker("x24-01", d_state_processes=1), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("limit_exceeded:d_state_processes", decision.reasons)

    def test_low_scratch_is_rejected(self):
        decision = evaluate_worker(make_worker("x24-01", scratch_free_gib=31), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("below_minimum:scratch_free_gib", decision.reasons)

    def test_full_root_disk_is_rejected(self):
        decision = evaluate_worker(make_worker("x24-01", root_disk_used_pct=86), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("limit_exceeded:root_disk_used_pct", decision.reasons)

    def test_stale_telemetry_is_rejected(self):
        decision = evaluate_worker(make_worker("x24-01", telemetry_age_seconds=16), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("limit_exceeded:telemetry_age_seconds", decision.reasons)

    def test_all_worker_resource_thresholds_are_enforced(self):
        cases = (
            ("load1_per_vcpu", 0.6, "limit_exceeded:load1_per_vcpu"),
            ("cpu_psi_some_avg10_pct", 6, "limit_exceeded:cpu_psi_some_avg10_pct"),
            ("io_psi_some_avg10_pct", 6, "limit_exceeded:io_psi_some_avg10_pct"),
            ("io_psi_full_avg10_pct", 6, "limit_exceeded:io_psi_full_avg10_pct"),
            ("memory_available_gib", 63, "below_minimum:memory_available_gib"),
        )
        for field, value, expected_reason in cases:
            with self.subTest(field=field):
                decision = evaluate_worker(make_worker("x24-01", **{field: value}), make_policy())
                self.assertFalse(decision.admitted)
                self.assertIn(expected_reason, decision.reasons)

    def test_public_route_or_missing_route_proof_is_rejected(self):
        public = evaluate_worker(make_worker("x24-01", public_route_used=True), make_policy())
        self.assertFalse(public.admitted)
        self.assertIn("required_flag_not_verified:public_route_used", public.reasons)
        missing = evaluate_worker(make_worker("x24-01", route_evidence_sha256=""), make_policy())
        self.assertFalse(missing.admitted)
        self.assertIn("missing_or_invalid_evidence_hash:route_evidence_sha256", missing.reasons)

    def test_cross_vpc_without_no_nat_evidence_is_rejected(self):
        policy = make_policy(require_same_vpc=False, allow_cross_vpc_private_sync=True)
        worker = make_worker(
            "x24-01",
            vpc_id="vpc-b",
            network_path_kind="vpc_peering",
            cross_vpc_transfer_cost_approved=True,
            no_nat_or_igw_data_path=False,
        )
        decision = evaluate_worker(worker, policy)
        self.assertFalse(decision.admitted)
        self.assertIn("required_flag_not_verified:no_nat_or_igw_data_path", decision.reasons)

    def test_missing_identity_hash_is_rejected(self):
        decision = evaluate_worker(make_worker("x24-01", identity_attestation_sha256=""), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("missing_or_invalid_evidence_hash:identity_attestation_sha256", decision.reasons)

    def test_wrong_worker_role_is_rejected(self):
        decision = evaluate_worker(make_worker("x24-01", role="observer"), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("wrong_worker_role", decision.reasons)

    def test_missing_required_worker_role_fails_closed(self):
        policy = make_policy()
        del policy["required_worker_role"]
        decision = evaluate_worker(make_worker("x24-01"), policy)
        self.assertFalse(decision.admitted)
        self.assertIn("required_worker_role_not_pinned", decision.reasons)
        result = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_role_not_pinned")

    def test_cross_vpc_is_blocked_by_default(self):
        decision = evaluate_worker(
            make_worker("x24-01", vpc_id="vpc-b", network_path_kind="vpc_peering"),
            make_policy(),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("cross_vpc_sync_disabled_or_vpc_identity_missing", decision.reasons)

    def test_cross_vpc_requires_explicit_private_route_and_cost_approval(self):
        policy = make_policy(require_same_vpc=False, allow_cross_vpc_private_sync=True)
        worker = make_worker(
            "x24-01",
            vpc_id="vpc-b",
            network_path_kind="vpc_peering",
            cross_vpc_transfer_cost_approved=True,
        )
        self.assertTrue(evaluate_worker(worker, policy).admitted)
        worker["cross_vpc_transfer_cost_approved"] = False
        decision = evaluate_worker(worker, policy)
        self.assertFalse(decision.admitted)
        self.assertIn("cross_vpc_transfer_cost_not_approved", decision.reasons)

    def test_cross_availability_zone_is_rejected(self):
        decision = evaluate_worker(
            make_worker("x24-01", availability_zone="us-east-2a"),
            make_policy(),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("cross_availability_zone_path_not_allowed", decision.reasons)

    def test_policy_cannot_disable_same_az_requirement(self):
        decision = evaluate_worker(
            make_worker("x24-01"),
            make_policy(require_same_availability_zone=False),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("same_availability_zone_requirement_not_enabled", decision.reasons)

    def test_conflicting_vpc_policy_flags_fail_closed(self):
        decision = evaluate_worker(
            make_worker("x24-01"),
            make_policy(require_same_vpc=True, allow_cross_vpc_private_sync=True),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("conflicting_vpc_policy_flags", decision.reasons)

    def test_incomplete_four_worker_roster_blocks_all_dispatch(self):
        result = plan_dispatch(
            four_workers()[:3],
            [{"task_id": "task-1", "cpu_slots": 2}],
            make_policy(),
        )
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_roster_incomplete")
        self.assertEqual(result["assignments"], [])

    def test_duplicate_worker_ids_block_all_dispatch(self):
        workers = four_workers()
        workers[3]["worker_id"] = workers[2]["worker_id"]
        result = plan_dispatch(workers, [{"task_id": "task-1"}], make_policy())
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_roster_has_duplicate_identity")

    def test_missing_pinned_worker_ids_block_all_dispatch(self):
        policy = make_policy()
        del policy["required_worker_ids"]
        result = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_roster_not_pinned")
        self.assertEqual(result["assignments"], [])

    def test_malformed_pinned_worker_ids_block_all_dispatch(self):
        malformed_rosters = (
            None,
            [],
            ["x24-01", "x24-02", "x24-03"],
            ["x24-01", "x24-02", "x24-03", "x24-03"],
            ["x24-01", "x24-02", "x24-03", " "],
            "x24-01,x24-02,x24-03,x24-04",
        )
        for roster in malformed_rosters:
            with self.subTest(roster=roster):
                result = plan_dispatch(
                    four_workers(),
                    [{"task_id": "task-1"}],
                    make_policy(required_worker_ids=roster),
                )
                self.assertFalse(result["dispatch_allowed"])
                self.assertEqual(result["reason"], "worker_roster_not_pinned")
                self.assertEqual(result["assignments"], [])

    def test_worker_ids_must_match_the_pinned_roster(self):
        policy = make_policy(
            required_worker_ids=["x24-01", "x24-02", "x24-03", "x24-05"]
        )
        result = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_roster_does_not_match_pinned_ids")
        self.assertEqual(result["assignments"], [])

    def test_missing_pinned_instance_map_blocks_all_dispatch(self):
        policy = make_policy()
        del policy["required_worker_instances"]
        decision = evaluate_worker(make_worker("x24-01"), policy)
        self.assertFalse(decision.admitted)
        self.assertIn("worker_instance_not_pinned", decision.reasons)
        result = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_instance_roster_not_pinned")
        self.assertEqual(result["assignments"], [])

    def test_incomplete_pinned_instance_map_blocks_all_dispatch(self):
        policy = make_policy()
        policy["required_worker_instances"]["x24-04"].pop("availability_zone")
        result = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_instance_roster_incomplete")
        self.assertEqual(result["assignments"], [])

    def test_extra_pinned_instance_mapping_blocks_all_dispatch(self):
        policy = make_policy()
        policy["required_worker_instances"]["x24-05"] = {
            "instance_id": "i-x24-05",
            "vpc_id": "vpc-a",
            "availability_zone": "us-east-2b",
        }
        result = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_instance_roster_not_pinned")
        self.assertEqual(result["assignments"], [])

    def test_physical_instance_and_vpc_must_match_pinned_identity(self):
        for field, value in (("instance_id", "i-other"), ("vpc_id", "vpc-other")):
            with self.subTest(field=field):
                decision = evaluate_worker(make_worker("x24-01", **{field: value}), make_policy())
                self.assertFalse(decision.admitted)
                self.assertIn("worker_instance_identity_mismatch:" + field, decision.reasons)

    def test_one_unhealthy_worker_blocks_partial_dispatch(self):
        workers = four_workers()
        workers[2]["io_psi_full_avg10_pct"] = 9
        result = plan_dispatch(workers, [{"task_id": "task-1"}], make_policy())
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_pool_not_fully_admitted")

    def test_all_four_workers_allow_at_most_two_distinct_assignments(self):
        tasks = [
            {"task_id": "task-1", "cpu_slots": 2},
            {"task_id": "task-2", "cpu_slots": 2},
            {"task_id": "task-3", "cpu_slots": 2},
        ]
        result = plan_dispatch(four_workers(), tasks, make_policy())
        self.assertTrue(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "admitted")
        self.assertEqual(len(result["assignments"]), 2)
        self.assertEqual(len({item["worker_id"] for item in result["assignments"]}), 2)

    def test_coordinator_identity_is_required(self):
        policy = make_policy()
        policy["coordinator"]["identity_attested"] = False
        result = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "coordinator_identity_not_attested")

    def test_coordinator_io_pressure_blocks_dispatch(self):
        policy = make_policy()
        policy["coordinator"]["io_psi_some_avg10_pct"] = 8
        result = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "coordinator_resource_envelope_not_admitted")

    def test_policy_template_is_disabled_and_fails_closed(self):
        policy_path = Path(__file__).with_name("moana-kernel-policy.example.json")
        with policy_path.open("r", encoding="utf-8") as handle:
            policy = json.load(handle)
        self.assertFalse(policy["dispatch_enabled"])
        self.assertFalse(policy["operator_approval"])
        self.assertEqual(policy["required_worker_count"], 4)
        self.assertFalse(policy["coordinator"]["identity_attested"])
        self.assertIsNone(policy["coordinator"]["telemetry_age_seconds"])

    def test_parallel_job_policy_cannot_exceed_two(self):
        result = plan_dispatch(
            four_workers(),
            [{"task_id": "task-1"}],
            make_policy(max_parallel_jobs=3),
        )
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "parallel_job_policy_exceeds_cap")

    def test_missing_operator_approval_blocks_dispatch(self):
        result = plan_dispatch(
            four_workers(),
            [{"task_id": "task-1"}],
            make_policy(operator_approval=False),
        )
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "operator_approval_required")

    def test_current_parallel_limit_blocks_dispatch(self):
        result = plan_dispatch(
            four_workers(),
            [{"task_id": "task-1"}],
            make_policy(),
            current_running_jobs=2,
        )
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "max_parallel_jobs_reached")

    def test_duplicate_task_ids_block_the_plan(self):
        result = plan_dispatch(
            four_workers(),
            [{"task_id": "same"}, {"task_id": "same"}],
            make_policy(),
        )
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "duplicate_task_id")

    def test_task_cpu_request_over_worker_budget_blocks_the_plan(self):
        result = plan_dispatch(
            four_workers(),
            [{"task_id": "task-1", "cpu_slots": 3}],
            make_policy(),
        )
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "task_cpu_request_exceeds_worker_budget")


if __name__ == "__main__":
    unittest.main()
