import json
import unittest
from pathlib import Path

from moana_admission import canonical_worker_roster_sha256, evaluate_worker, plan_dispatch


HASH_A = "a" * 64
HASH_B = "b" * 64
HASH_C = "c" * 64
TEST_ROSTER_REVISION = "test-canonical-roster-v1"
TEST_ROSTER = {
    f"x24-0{index}": {
        "role": "x24-compute",
        "instance_id": f"i-x24-0{index}",
        "instance_type": "i8g.24xlarge",
        "architecture": "aarch64",
        "vpc_id": "vpc-a",
        "region": "us-east-2",
        "availability_zone": "us-east-2b",
        "availability_zone_id": "use2-az2",
    }
    for index in range(1, 5)
}
TEST_ROSTER_SHA256 = canonical_worker_roster_sha256(TEST_ROSTER)


def make_coordinator(**overrides):
    record = {
        "role": "x48-coordinator",
        "instance_id": "i-x48-coordinator",
        "vpc_id": "vpc-a",
        "region": "us-east-2",
        "availability_zone": "us-east-2b",
        "availability_zone_id": "use2-az2",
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
        "schema_version": "moana-admission-policy-v5",
        "dispatch_enabled": True,
        "operator_approval": True,
        "required_worker_role": "x24-compute",
        "required_worker_architecture": "aarch64",
        "required_worker_instance_type_suffix": ".24xlarge",
        "required_worker_count": 4,
        "min_ready_workers": 4,
        "required_worker_ids": ["x24-01", "x24-02", "x24-03", "x24-04"],
        "worker_roster_revision": TEST_ROSTER_REVISION,
        "worker_roster_attested": True,
        "worker_roster_sha256": TEST_ROSTER_SHA256,
        "worker_roster_attestation_sha256": HASH_A,
        "worker_roster": {worker_id: dict(entry) for worker_id, entry in TEST_ROSTER.items()},
        "max_heartbeat_age_seconds": 15,
        "required_plugin_abi": "moana-plugin-abi-v1",
        "required_kernel_digest_sha256": HASH_C,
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
        **dict(TEST_ROSTER[worker_id]),
        "worker_roster_revision": TEST_ROSTER_REVISION,
        "worker_roster_sha256": TEST_ROSTER_SHA256,
        "registration_attested": True,
        "registration_attestation_sha256": HASH_A,
        "signed_heartbeat_verified": True,
        "signed_heartbeat_sha256": HASH_B,
        "heartbeat_age_seconds": 1,
        "persistent_scratch_verified": True,
        "scratch_volume_id": "vol-" + worker_id,
        "scratch_mountpoint": "/mnt/moana-scratch",
        "scratch_filesystem_uuid": "fs-" + worker_id,
        "scratch_mount_evidence_sha256": HASH_C,
        "plugin_abi_verified": True,
        "plugin_abi": "moana-plugin-abi-v1",
        "plugin_abi_sha256": HASH_A,
        "kernel_digest_verified": True,
        "kernel_digest_sha256": HASH_C,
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

    def test_worker_identity_must_match_attested_roster(self):
        decision = evaluate_worker(make_worker("x24-01", instance_id="i-impostor"), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("worker_identity_mismatch:instance_id", decision.reasons)

    def test_worker_architecture_and_instance_type_must_match_roster(self):
        decision = evaluate_worker(
            make_worker("x24-01", architecture="x86_64", instance_type="c8g.24xlarge"),
            make_policy(),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("worker_identity_mismatch:architecture", decision.reasons)
        self.assertIn("worker_identity_mismatch:instance_type", decision.reasons)

    def test_roster_digest_rejects_extra_or_missing_identity_fields(self):
        malformed = {worker_id: dict(entry) for worker_id, entry in TEST_ROSTER.items()}
        malformed["x24-01"]["unexpected"] = "value"
        self.assertIsNone(canonical_worker_roster_sha256(malformed))

    def test_worker_must_echo_pinned_roster_revision_and_digest(self):
        decision = evaluate_worker(
            make_worker("x24-01", worker_roster_revision="stale-roster", worker_roster_sha256=HASH_B),
            make_policy(),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("worker_roster_revision_mismatch", decision.reasons)
        self.assertIn("worker_roster_hash_mismatch", decision.reasons)

    def test_missing_roster_attestation_fails_closed(self):
        decision = evaluate_worker(make_worker("x24-01"), make_policy(worker_roster_attested=False))
        self.assertFalse(decision.admitted)
        self.assertIn("worker_roster_not_attested", decision.reasons)

    def test_roster_revision_is_required(self):
        decision = evaluate_worker(
            make_worker("x24-01"),
            make_policy(worker_roster_revision=""),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("worker_roster_revision_missing", decision.reasons)

    def test_roster_attestation_digest_is_required(self):
        decision = evaluate_worker(
            make_worker("x24-01"),
            make_policy(worker_roster_attestation_sha256=""),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("worker_roster_attestation_hash_missing", decision.reasons)

    def test_roster_digest_mismatch_blocks_dispatch_before_assignment(self):
        result = plan_dispatch(
            four_workers(),
            [{"task_id": "task-1"}],
            make_policy(worker_roster_sha256=HASH_B),
        )
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_roster_hash_mismatch")
        self.assertEqual(result["assignments"], [])

    def test_roster_keys_must_match_pinned_worker_ids(self):
        policy = make_policy()
        policy["worker_roster"]["x24-99"] = policy["worker_roster"].pop("x24-04")
        result = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "worker_roster_does_not_match_pinned_ids")

    def test_roster_digest_is_independent_of_mapping_insertion_order(self):
        reversed_roster = dict(reversed(list(TEST_ROSTER.items())))
        self.assertEqual(canonical_worker_roster_sha256(TEST_ROSTER), canonical_worker_roster_sha256(reversed_roster))

    def test_registration_attestation_is_required(self):
        decision = evaluate_worker(make_worker("x24-01", registration_attested=False), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("registration_attested_missing", decision.reasons)

    def test_signed_heartbeat_must_be_verified_and_fresh(self):
        missing = evaluate_worker(make_worker("x24-01", signed_heartbeat_verified=False), make_policy())
        stale = evaluate_worker(make_worker("x24-01", heartbeat_age_seconds=20), make_policy())
        self.assertFalse(missing.admitted)
        self.assertIn("signed_heartbeat_verified_missing", missing.reasons)
        self.assertFalse(stale.admitted)
        self.assertIn("stale_signed_heartbeat", stale.reasons)

    def test_signed_heartbeat_hash_is_required(self):
        decision = evaluate_worker(make_worker("x24-01", signed_heartbeat_sha256=""), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("missing_or_invalid_signed_heartbeat_sha256", decision.reasons)

    def test_persistent_scratch_requires_verified_mount_identity(self):
        missing_flag = evaluate_worker(make_worker("x24-01", persistent_scratch_verified=False), make_policy())
        missing_mount = evaluate_worker(make_worker("x24-01", scratch_filesystem_uuid=""), make_policy())
        self.assertFalse(missing_flag.admitted)
        self.assertIn("persistent_scratch_verified_missing", missing_flag.reasons)
        self.assertFalse(missing_mount.admitted)
        self.assertIn("missing_scratch_filesystem_uuid", missing_mount.reasons)

    def test_persistent_scratch_requires_volume_mount_and_evidence_hash(self):
        cases = (
            ("scratch_volume_id", "", "missing_scratch_volume_id"),
            ("scratch_mountpoint", "relative/path", "missing_scratch_mountpoint"),
            ("scratch_mount_evidence_sha256", "", "missing_or_invalid_scratch_mount_evidence_sha256"),
        )
        for field, value, expected in cases:
            with self.subTest(field=field):
                decision = evaluate_worker(make_worker("x24-01", **{field: value}), make_policy())
                self.assertFalse(decision.admitted)
                self.assertIn(expected, decision.reasons)

    def test_plugin_abi_must_match_required_runtime_abi(self):
        decision = evaluate_worker(make_worker("x24-01", plugin_abi="moana-plugin-abi-v0"), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("plugin_abi_mismatch", decision.reasons)

    def test_plugin_abi_evidence_hash_is_required(self):
        decision = evaluate_worker(make_worker("x24-01", plugin_abi_sha256=""), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("missing_or_invalid_plugin_abi_sha256", decision.reasons)

    def test_kernel_digest_must_match_required_runtime_digest(self):
        decision = evaluate_worker(make_worker("x24-01", kernel_digest_sha256=HASH_B), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("kernel_digest_mismatch", decision.reasons)

    def test_policy_requires_plugin_abi_and_kernel_digest(self):
        missing_abi = evaluate_worker(make_worker("x24-01"), make_policy(required_plugin_abi=""))
        missing_digest = evaluate_worker(make_worker("x24-01"), make_policy(required_kernel_digest_sha256=""))
        self.assertIn("required_plugin_abi_missing", missing_abi.reasons)
        self.assertIn("required_kernel_digest_missing", missing_digest.reasons)

    def test_kernel_digest_verification_flag_is_required(self):
        decision = evaluate_worker(make_worker("x24-01", kernel_digest_verified=False), make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("required_flag_not_verified:kernel_digest_verified", decision.reasons)

    def test_registration_attestation_hash_must_be_valid(self):
        decision = evaluate_worker(
            make_worker("x24-01", registration_attestation_sha256="not-a-sha256"),
            make_policy(),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("missing_or_invalid_registration_attestation_sha256", decision.reasons)

    def test_cross_vpc_is_blocked_by_default(self):
        decision = evaluate_worker(
            make_worker("x24-01", vpc_id="vpc-b", network_path_kind="vpc_peering"),
            make_policy(),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("cross_vpc_sync_disabled_or_vpc_identity_missing", decision.reasons)

    def test_cross_vpc_requires_explicit_private_route_and_cost_approval(self):
        policy = make_policy(require_same_vpc=False, allow_cross_vpc_private_sync=True)
        policy["worker_roster"]["x24-01"]["vpc_id"] = "vpc-b"
        policy["worker_roster_sha256"] = canonical_worker_roster_sha256(policy["worker_roster"])
        worker = make_worker(
            "x24-01",
            vpc_id="vpc-b",
            worker_roster_sha256=policy["worker_roster_sha256"],
            network_path_kind="vpc_peering",
            cross_vpc_transfer_cost_approved=True,
        )
        self.assertTrue(evaluate_worker(worker, policy).admitted)
        worker["cross_vpc_transfer_cost_approved"] = False
        decision = evaluate_worker(worker, policy)
        self.assertFalse(decision.admitted)
        self.assertIn("cross_vpc_transfer_cost_not_approved", decision.reasons)

    def test_cross_availability_zone_id_is_rejected(self):
        decision = evaluate_worker(
            make_worker("x24-01", availability_zone_id="use2-az1"),
            make_policy(),
        )
        self.assertFalse(decision.admitted)
        self.assertIn("cross_availability_zone_id_not_allowed", decision.reasons)

    def test_account_local_az_names_may_differ_when_az_id_matches(self):
        roster = {worker_id: dict(entry) for worker_id, entry in TEST_ROSTER.items()}
        roster["x24-01"]["availability_zone"] = "us-east-2a"
        roster_hash = canonical_worker_roster_sha256(roster)
        policy = make_policy(
            worker_roster=roster,
            worker_roster_sha256=roster_hash,
        )
        worker = make_worker(
            "x24-01",
            availability_zone="us-east-2a",
            worker_roster_sha256=roster_hash,
        )
        decision = evaluate_worker(worker, policy)
        self.assertTrue(decision.admitted)
        self.assertEqual(decision.reasons, ())

    def test_region_mismatch_is_rejected_even_when_az_id_matches(self):
        roster = {worker_id: dict(entry) for worker_id, entry in TEST_ROSTER.items()}
        roster["x24-01"]["region"] = "us-east-1"
        roster_hash = canonical_worker_roster_sha256(roster)
        policy = make_policy(
            worker_roster=roster,
            worker_roster_sha256=roster_hash,
        )
        worker = make_worker(
            "x24-01",
            region="us-east-1",
            worker_roster_sha256=roster_hash,
        )
        decision = evaluate_worker(worker, policy)
        self.assertFalse(decision.admitted)
        self.assertIn("cross_region_path_not_allowed", decision.reasons)

    def test_missing_az_id_fails_closed(self):
        worker = make_worker("x24-01")
        del worker["availability_zone_id"]
        decision = evaluate_worker(worker, make_policy())
        self.assertFalse(decision.admitted)
        self.assertIn("missing_identity_field:availability_zone_id", decision.reasons)
        self.assertIn("missing_worker_availability_zone_id", decision.reasons)

    def test_old_policy_schema_fails_closed(self):
        policy = make_policy(schema_version="moana-admission-policy-v4")
        worker_decision = evaluate_worker(make_worker("x24-01"), policy)
        self.assertFalse(worker_decision.admitted)
        self.assertIn("unsupported_policy_schema", worker_decision.reasons)
        dispatch = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(dispatch["dispatch_allowed"])
        self.assertEqual(dispatch["reason"], "unsupported_policy_schema")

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

    def test_coordinator_region_and_az_id_are_required(self):
        policy = make_policy()
        del policy["coordinator"]["availability_zone_id"]
        result = plan_dispatch(four_workers(), [{"task_id": "task-1"}], policy)
        self.assertFalse(result["dispatch_allowed"])
        self.assertEqual(result["reason"], "coordinator_identity_incomplete")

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
        self.assertEqual(policy["schema_version"], "moana-admission-policy-v5")
        self.assertFalse(policy["dispatch_enabled"])
        self.assertFalse(policy["operator_approval"])
        self.assertEqual(policy["required_worker_count"], 4)
        self.assertEqual(policy["required_worker_architecture"], "aarch64")
        self.assertEqual(policy["required_worker_instance_type_suffix"], ".24xlarge")
        self.assertFalse(policy["require_same_vpc"])
        self.assertTrue(policy["allow_cross_vpc_private_sync"])
        self.assertEqual(policy["allowed_cross_vpc_private_path_kinds"], ["vpc_peering", "transit_gateway"])
        self.assertEqual(set(policy["allowed_network_path_kinds"]), {"same_vpc", "vpc_peering", "transit_gateway"})
        self.assertTrue(policy["require_same_availability_zone"])
        self.assertIn("region", policy["coordinator"])
        self.assertIn("availability_zone_id", policy["coordinator"])
        self.assertFalse(policy["worker_roster_attested"])
        self.assertEqual(policy["worker_roster"], {})
        self.assertEqual(policy["worker_roster_sha256"], "")
        self.assertEqual(policy["max_heartbeat_age_seconds"], 15)
        self.assertEqual(policy["required_plugin_abi"], "moana-plugin-abi-v1")
        self.assertEqual(policy["required_kernel_digest_sha256"], "")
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


    def test_x24_instance_size_is_enforced_even_when_roster_matches(self):
        policy = make_policy()
        roster = {worker_id: dict(entry) for worker_id, entry in TEST_ROSTER.items()}
        roster["x24-01"]["instance_type"] = "r8gd.16xlarge"
        roster_hash = canonical_worker_roster_sha256(roster)
        policy["worker_roster"] = roster
        policy["worker_roster_sha256"] = roster_hash
        worker = make_worker(
            "x24-01",
            instance_type="r8gd.16xlarge",
            worker_roster_sha256=roster_hash,
        )
        decision = evaluate_worker(worker, policy)
        self.assertFalse(decision.admitted)
        self.assertIn("worker_instance_type_size_not_allowed", decision.reasons)
        self.assertNotIn("worker_identity_mismatch:instance_type", decision.reasons)

    def test_x24_architecture_is_enforced_even_when_roster_matches(self):
        policy = make_policy()
        roster = {worker_id: dict(entry) for worker_id, entry in TEST_ROSTER.items()}
        roster["x24-01"]["architecture"] = "x86_64"
        roster_hash = canonical_worker_roster_sha256(roster)
        policy["worker_roster"] = roster
        policy["worker_roster_sha256"] = roster_hash
        worker = make_worker(
            "x24-01",
            architecture="x86_64",
            worker_roster_sha256=roster_hash,
        )
        decision = evaluate_worker(worker, policy)
        self.assertFalse(decision.admitted)
        self.assertIn("worker_architecture_not_allowed", decision.reasons)
        self.assertNotIn("worker_identity_mismatch:architecture", decision.reasons)

    def test_missing_x24_architecture_or_size_policy_fails_closed(self):
        for field in (
            "required_worker_architecture",
            "required_worker_instance_type_suffix",
        ):
            with self.subTest(field=field):
                policy = make_policy()
                del policy[field]
                decision = evaluate_worker(make_worker("x24-01"), policy)
                self.assertFalse(decision.admitted)
                expected = (
                    "required_worker_architecture_missing_or_invalid"
                    if field == "required_worker_architecture"
                    else "required_worker_instance_type_suffix_missing_or_invalid"
                )
                self.assertIn(expected, decision.reasons)

    def test_malformed_instance_type_suffix_fails_closed(self):
        for suffix in ("", "24xlarge", ".xlarge", ".24large", None):
            with self.subTest(suffix=suffix):
                decision = evaluate_worker(
                    make_worker("x24-01"),
                    make_policy(required_worker_instance_type_suffix=suffix),
                )
                self.assertFalse(decision.admitted)
                self.assertIn(
                    "required_worker_instance_type_suffix_missing_or_invalid",
                    decision.reasons,
                )


if __name__ == "__main__":
    unittest.main()
