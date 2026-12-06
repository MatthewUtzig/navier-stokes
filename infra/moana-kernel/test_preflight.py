#!/usr/bin/env python3
import json
import unittest
from pathlib import Path

from preflight import validate_manifest


ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "workers.template.json"
GOOD_METRICS = {
    "cpu_psi_avg10": 1.0,
    "io_psi_avg10": 1.0,
    "io_full_psi_avg10": 0.1,
    "memory_available_gib": 64.0,
    "logical_cpus": 192,
    "load_per_cpu": 0.1,
    "d_state_count": 0,
    "scratch_mount_verified": True,
    "scratch_free_gib": 128.0,
    "scratch_free_inodes": 100000,
}


def ready_manifest():
    manifest = json.loads(TEMPLATE.read_text())
    manifest["authorization"].update({
        "dispatch_authorized": True,
        "worker_claim_authorized": True,
        "policy_signature_verified": True,
        "policy_receipt_ref": "moana-policy://test/receipt-v2",
    })
    manifest["coordinator"].update({
        "identity_registered": True,
        "authenticated": True,
        "vpc_id": "vpc-test",
        "az_id": "use1-az1",
        "private_ip": "10.42.0.1",
        "route_table_id": "rtb-coordinator",
        "cpu_cores": 192,
        "active_jobs": 0,
        "queued_jobs": 0,
    })
    for i, worker in enumerate(manifest["workers"], start=1):
        worker.update({
            "instance_type": "m8gd.24xlarge",
            "instance_id": f"i-test-{i}",
            "worker_id": f"test-worker-{i}",
            "status": "ready",
            "identity_registered": True,
            "authenticated": True,
            "private_ip": f"10.42.0.{i+10}",
            "vpc_id": "vpc-test",
            "az_id": "use1-az1",
            "auth_ref": f"secrets://moana/test-worker-{i}",
            "heartbeat_age_seconds": 5,
            "heartbeat_signature_verified": True,
            "telemetry_sample_count": 3,
            "telemetry_age_seconds": 5,
            "telemetry_signature_verified": True,
            "cpu_cores": 96,
            "free_memory_gib": 32,
            "cpu_psi_avg10": 1.0,
            "io_psi_avg10": 1.0,
            "io_full_psi_avg10": 0.1,
            "load_per_cpu": 0.1,
            "d_state_count": 0,
            "scratch_mount_verified": True,
            "scratch_free_gib": 128,
            "scratch_free_inodes": 100000,
            "active_jobs": 0,
            "queued_jobs": 0,
        })
        worker["network_path"].update({
            "kind": "same_vpc",
            "route_table_id": f"rtb-worker-{i}",
            "route_target_type": "local",
            "route_target_verified": True,
            "private_route_verified": True,
            "same_az_verified": True,
            "public_egress": False,
            "transfer_cost_class": "same-vpc-same-az-private-ip",
        })
    return manifest


class MoanaPreflightTests(unittest.TestCase):
    def test_unconfigured_template_fails_closed(self):
        errors = validate_manifest(json.loads(TEMPLATE.read_text()), GOOD_METRICS)
        self.assertTrue(errors)
        self.assertTrue(any("dispatch_authorized" in error for error in errors))
        self.assertTrue(any("worker_id" in error for error in errors))
        self.assertTrue(any("instance_type" in error for error in errors))

    def test_four_ready_exact_x24_workers_pass(self):
        self.assertEqual(validate_manifest(ready_manifest(), GOOD_METRICS), [])

    def test_dispatch_authorization_is_required(self):
        manifest = ready_manifest()
        manifest["authorization"]["dispatch_authorized"] = False
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("dispatch_authorized" in error for error in errors))

    def test_worker_claim_authorization_is_required(self):
        manifest = ready_manifest()
        manifest["authorization"]["worker_claim_authorized"] = False
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("worker_claim_authorized" in error for error in errors))

    def test_policy_receipt_must_be_verified_and_referenced(self):
        manifest = ready_manifest()
        manifest["authorization"]["policy_signature_verified"] = False
        manifest["authorization"]["policy_receipt_ref"] = None
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("policy_signature_verified" in error for error in errors))
        self.assertTrue(any("policy_receipt_ref" in error for error in errors))

    def test_worker_roles_must_match_the_four_distinct_assignments(self):
        manifest = ready_manifest()
        manifest["workers"][2]["role"] = "certificate-interval"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("role must match the canonical four-worker assignment" in error for error in errors))

    def test_wrong_instance_types_are_rejected(self):
        for instance_type in ("r8gd.16xlarge", "i4g.16xlarge"):
            with self.subTest(instance_type=instance_type):
                manifest = ready_manifest()
                manifest["workers"][0]["instance_type"] = instance_type
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any("instance_type must be exactly" in error for error in errors))

    def test_wrong_vcpu_count_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["cpu_cores"] = 64
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("cpu_cores must be exactly 96" in error for error in errors))

    def test_cross_vpc_is_rejected_even_with_private_peering(self):
        manifest = ready_manifest()
        worker = manifest["workers"][0]
        worker["vpc_id"] = "vpc-other"
        worker["network_path"].update({
            "kind": "vpc_peering",
            "route_target_type": "peering",
            "route_target_verified": True,
            "private_route_verified": True,
            "public_egress": False,
        })
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("exact VPC" in error for error in errors))
        self.assertTrue(any("only same_vpc paths" in error for error in errors))

    def test_az_mismatch_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["az_id"] = "use1-az2"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("exact AZ ID" in error for error in errors))

    def test_nonlocal_route_target_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["network_path"]["route_target_type"] = "transit-gateway"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("VPC local route" in error for error in errors))

    def test_unverified_route_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["network_path"]["route_target_verified"] = False
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("route_target_verified" in error for error in errors))

    def test_worker_identity_must_be_registered_and_authenticated(self):
        manifest = ready_manifest()
        manifest["workers"][0]["authenticated"] = False
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("authenticated must be true" in error for error in errors))

    def test_coordinator_identity_is_required(self):
        manifest = ready_manifest()
        manifest["coordinator"]["identity_registered"] = False
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("coordinator.identity_registered" in error for error in errors))

    def test_heartbeat_signature_is_required(self):
        manifest = ready_manifest()
        manifest["workers"][0]["heartbeat_signature_verified"] = False
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("heartbeat_signature_verified" in error for error in errors))

    def test_stale_heartbeat_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["heartbeat_age_seconds"] = 600
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("heartbeat is missing, invalid, or stale" in error for error in errors))

    def test_three_fresh_telemetry_samples_are_required(self):
        manifest = ready_manifest()
        manifest["workers"][0]["telemetry_sample_count"] = 2
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("at least 3 fresh telemetry samples" in error for error in errors))

    def test_stale_or_unsigned_telemetry_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["telemetry_age_seconds"] = 600
        manifest["workers"][1]["telemetry_signature_verified"] = False
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("telemetry snapshot is stale" in error for error in errors))
        self.assertTrue(any("telemetry_signature_verified" in error for error in errors))

    def test_high_cpu_or_io_pressure_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["io_psi_avg10"] = 50.0
        metrics = dict(GOOD_METRICS, cpu_psi_avg10=50.0)
        errors = validate_manifest(manifest, metrics)
        self.assertTrue(any("I/O PSI exceeds" in error for error in errors))
        self.assertTrue(any("CPU PSI exceeds" in error for error in errors))

    def test_high_load_per_cpu_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["load_per_cpu"] = 1.2
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("load per CPU exceeds" in error for error in errors))

    def test_excessive_d_state_processes_are_rejected(self):
        metrics = dict(GOOD_METRICS, d_state_count=3)
        errors = validate_manifest(ready_manifest(), metrics)
        self.assertTrue(any("d_state_count is invalid or exceeds" in error for error in errors))

    def test_missing_scratch_mount_or_space_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["scratch_mount_verified"] = False
        manifest["workers"][1]["scratch_free_gib"] = 4
        metrics = dict(GOOD_METRICS, scratch_mount_verified=False)
        errors = validate_manifest(manifest, metrics)
        self.assertTrue(any("scratch_mount_verified must be true" in error for error in errors))
        self.assertTrue(any("scratch_free_gib is below" in error for error in errors))

    def test_active_or_queued_jobs_block_new_admission(self):
        manifest = ready_manifest()
        manifest["workers"][0]["active_jobs"] = 1
        manifest["coordinator"]["queued_jobs"] = 1
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("active_jobs must be integer 0" in error for error in errors))
        self.assertTrue(any("queued_jobs must be integer 0" in error for error in errors))

    def test_coordinator_memory_reserve_is_enforced(self):
        metrics = dict(GOOD_METRICS, memory_available_gib=20.0)
        errors = validate_manifest(ready_manifest(), metrics)
        self.assertTrue(any("below reserve plus active-job budget" in error for error in errors))

    def test_two_or_four_way_parallelism_is_rejected(self):
        for parallel in (2, 4):
            with self.subTest(parallel=parallel):
                manifest = ready_manifest()
                manifest["resource_policy"]["max_parallel_workers"] = parallel
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any("max_parallel_workers must equal integer 1" in error for error in errors))

    def test_public_egress_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["network_path"]["public_egress"] = True
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("public egress must be false" in error for error in errors))

    def test_non_private_worker_ip_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["private_ip"] = "8.8.8.8"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("private_ip" in error for error in errors))

    def test_nonfinite_and_negative_metrics_fail_closed(self):
        for field, value in (
            ("cpu_psi_avg10", float("nan")),
            ("io_psi_avg10", float("inf")),
            ("io_full_psi_avg10", -1.0),
            ("memory_available_gib", float("inf")),
            ("load_per_cpu", float("nan")),
            ("scratch_free_gib", -1.0),
        ):
            with self.subTest(field=field):
                metrics = dict(GOOD_METRICS)
                metrics[field] = value
                errors = validate_manifest(ready_manifest(), metrics)
                self.assertTrue(errors, field)

    def test_boolean_values_are_not_accepted_as_integer_schema_fields(self):
        manifest = ready_manifest()
        manifest["schema_version"] = True
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("schema_version must be integer 2" in error for error in errors))

    def test_nonobject_manifest_or_metrics_fail_closed(self):
        self.assertIn("manifest must be an object", validate_manifest(None, GOOD_METRICS))
        self.assertIn("coordinator metrics must be an object", validate_manifest(ready_manifest(), None))

    def test_unrepresentably_large_heartbeat_fails_closed(self):
        manifest = ready_manifest()
        manifest["workers"][0]["heartbeat_age_seconds"] = 10 ** 10000
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("heartbeat is missing, invalid, or stale" in error for error in errors))


if __name__ == "__main__":
    unittest.main(verbosity=2)
