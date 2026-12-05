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
}


def ready_manifest():
    manifest = json.loads(TEMPLATE.read_text())
    manifest["coordinator"].update({"vpc_id": "vpc-test", "private_ip": "10.42.0.1"})
    for i, worker in enumerate(manifest["workers"], start=1):
        worker.update({
            "worker_id": f"test-worker-{i}",
            "status": "ready",
            "private_ip": f"10.42.0.{i+10}",
            "vpc_id": "vpc-test",
            "auth_ref": f"secrets://moana/test-worker-{i}",
            "heartbeat_age_seconds": 5,
            "free_memory_gib": 32,
            "cpu_psi_avg10": 1.0,
            "io_psi_avg10": 1.0,
        })
        worker["network_path"].update({
            "kind": "same_vpc",
            "private_route_verified": True,
            "public_egress": False,
        })
    return manifest


class MoanaPreflightTests(unittest.TestCase):
    def test_unconfigured_template_fails_closed(self):
        manifest = json.loads(TEMPLATE.read_text())
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(errors)
        self.assertTrue(any("worker_id" in error for error in errors))
        self.assertTrue(any("private_ip" in error for error in errors))

    def test_four_ready_private_workers_pass(self):
        self.assertEqual(validate_manifest(ready_manifest(), GOOD_METRICS), [])

    def test_vpc_mismatch_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["vpc_id"] = "vpc-other"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("VPC differs" in error for error in errors))

    def test_public_egress_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["network_path"]["public_egress"] = True
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("public egress" in error for error in errors))

    def test_missing_route_verification_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["network_path"]["private_route_verified"] = False
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("route has not been verified" in error for error in errors))

    def test_stale_heartbeat_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["heartbeat_age_seconds"] = 600
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("stale" in error for error in errors))

    def test_missing_secret_reference_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["auth_ref"] = "ghp_not-a-secret-reference"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("auth_ref" in error for error in errors))

    def test_high_io_pressure_is_rejected(self):
        metrics = dict(GOOD_METRICS, io_psi_avg10=50.0)
        errors = validate_manifest(ready_manifest(), metrics)
        self.assertTrue(any("I/O PSI exceeds" in error for error in errors))

    def test_four_way_parallelism_is_rejected(self):
        manifest = ready_manifest()
        manifest["resource_policy"]["max_parallel_workers"] = 4
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("max_parallel_workers must be integer 2" in error for error in errors))

    def test_boolean_coordinator_limits_are_rejected(self):
        manifest = ready_manifest()
        manifest["coordinator"]["max_jobs"] = True
        manifest["coordinator"]["cpu_slots"] = True
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("coordinator.max_jobs must be integer 1" in error for error in errors))
        self.assertTrue(any("coordinator.cpu_slots must be integer 1" in error for error in errors))

    def test_boolean_resource_count_is_rejected_as_non_integer(self):
        manifest = ready_manifest()
        manifest["resource_policy"]["max_parallel_workers"] = True
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("max_parallel_workers must be integer 2" in error for error in errors))

    def test_non_private_worker_ip_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["private_ip"] = "8.8.8.8"
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("private_ip" in error for error in errors))

    def test_verified_private_vpc_peering_is_allowed(self):
        manifest = ready_manifest()
        worker = manifest["workers"][0]
        worker["vpc_id"] = "vpc-peer"
        worker["network_path"].update({
            "kind": "vpc_peering",
            "route_id": "pcx-test",
            "private_route_verified": True,
            "public_egress": False,
        })
        self.assertEqual(validate_manifest(manifest, GOOD_METRICS), [])

    def test_malformed_policy_fails_closed_without_crashing(self):
        manifest = ready_manifest()
        manifest["resource_policy"]["per_job_memory_gib"] = "eight"
        manifest["resource_policy"]["worker_min_cpu_cores"] = None
        manifest["network_policy"]["allowed_path_kinds"] = None
        manifest["workers"][0]["network_path"]["kind"] = []
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(errors)

    def test_non_finite_coordinator_metrics_are_rejected(self):
        for key in GOOD_METRICS:
            for value in (float("nan"), float("inf"), float("-inf"), 10**10000):
                with self.subTest(metric=key, value_type=type(value).__name__):
                    metrics = dict(GOOD_METRICS)
                    metrics[key] = value
                    errors = validate_manifest(ready_manifest(), metrics)
                    self.assertTrue(
                        any(f"coordinator metric {key}" in error for error in errors)
                    )

    def test_non_finite_worker_telemetry_is_rejected(self):
        fields = {
            "heartbeat_age_seconds": "heartbeat is missing, invalid, or stale",
            "cpu_cores": "worker must expose at least",
            "free_memory_gib": "free memory is below",
            "cpu_psi_avg10": "CPU PSI is missing, invalid",
            "io_psi_avg10": "I/O PSI is missing, invalid",
        }
        for field, expected in fields.items():
            for value in (float("nan"), float("inf"), float("-inf"), 10**10000):
                with self.subTest(field=field, value_type=type(value).__name__):
                    manifest = ready_manifest()
                    manifest["workers"][0][field] = value
                    errors = validate_manifest(manifest, GOOD_METRICS)
                    self.assertTrue(any(expected in error for error in errors))

    def test_non_finite_resource_thresholds_are_rejected(self):
        fields = (
            "heartbeat_ttl_seconds",
            "cpu_psi_avg10_max",
            "io_psi_avg10_max",
            "io_full_psi_avg10_max",
            "coordinator_memory_reserve_gib",
        )
        for field in fields:
            for value in (float("nan"), float("inf"), float("-inf"), 10**10000):
                with self.subTest(field=field, value_type=type(value).__name__):
                    manifest = ready_manifest()
                    manifest["resource_policy"][field] = value
                    errors = validate_manifest(manifest, GOOD_METRICS)
                    self.assertTrue(
                        any(f"resource_policy.{field}" in error for error in errors)
                    )

    def test_negative_pressure_metrics_are_rejected(self):
        for key in ("cpu_psi_avg10", "io_psi_avg10", "io_full_psi_avg10"):
            with self.subTest(coordinator_metric=key):
                metrics = dict(GOOD_METRICS)
                metrics[key] = -0.01
                errors = validate_manifest(ready_manifest(), metrics)
                self.assertTrue(
                    any(f"coordinator metric {key}" in error for error in errors)
                )
        for key in ("cpu_psi_avg10", "io_psi_avg10"):
            with self.subTest(worker_metric=key):
                manifest = ready_manifest()
                manifest["workers"][0][key] = -0.01
                errors = validate_manifest(manifest, GOOD_METRICS)
                self.assertTrue(any("negative" in error for error in errors))

    def test_json_nan_and_infinity_tokens_cannot_bypass_admission(self):
        metrics = json.loads(
            '{"cpu_psi_avg10": NaN, "io_psi_avg10": 1.0, '
            '"io_full_psi_avg10": 0.1, "memory_available_gib": 64.0}'
        )
        manifest = ready_manifest()
        manifest["resource_policy"]["heartbeat_ttl_seconds"] = float("inf")
        errors = validate_manifest(manifest, metrics)
        self.assertTrue(
            any("coordinator metric cpu_psi_avg10" in error for error in errors)
        )
        self.assertTrue(
            any("heartbeat_ttl_seconds must be positive" in error for error in errors)
        )

    def test_unknown_network_path_kinds_are_rejected(self):
        manifest = ready_manifest()
        manifest["network_policy"]["allowed_path_kinds"].append("public")
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(
            any("allowed_path_kinds must contain exactly" in error for error in errors)
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
