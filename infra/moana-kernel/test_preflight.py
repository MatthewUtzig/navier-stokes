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
    "load1": 2.0,
    "cpu_cores": 96,
    "root_free_gib": 100.0,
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
            "load1": 2.0,
            "root_free_gib": 100.0,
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
        self.assertTrue(any("max_parallel_workers must equal 2" in error for error in errors))


    def test_high_normalized_load_is_rejected(self):
        metrics = dict(GOOD_METRICS, load1=80.0, cpu_cores=96)
        errors = validate_manifest(ready_manifest(), metrics)
        self.assertTrue(any("coordinator normalized load" in error for error in errors))

    def test_low_coordinator_root_headroom_is_rejected(self):
        metrics = dict(GOOD_METRICS, root_free_gib=2.0)
        errors = validate_manifest(ready_manifest(), metrics)
        self.assertTrue(any("coordinator root filesystem" in error for error in errors))

    def test_low_worker_root_headroom_is_rejected(self):
        manifest = ready_manifest()
        manifest["workers"][0]["root_free_gib"] = 1.0
        errors = validate_manifest(manifest, GOOD_METRICS)
        self.assertTrue(any("x24-1: root filesystem" in error for error in errors))

    def test_nonfinite_load_is_rejected(self):
        metrics = dict(GOOD_METRICS, load1=float("nan"))
        errors = validate_manifest(ready_manifest(), metrics)
        self.assertTrue(any("coordinator load1 or cpu_cores" in error for error in errors))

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


if __name__ == "__main__":
    unittest.main(verbosity=2)
