import copy
import unittest
from datetime import datetime, timedelta, timezone

from vpc_handoff import AdmissionError, validate_manifest


NOW = datetime(2026, 12, 5, 23, 50, tzinfo=timezone.utc)
POLICY_SHA = "c" * 64
VPC_CIDRS = ["10.0.0.0/8"]


def valid_manifest():
    return {
        "schema_version": "1",
        "task_id": "NS-25",
        "branch": "research/NS-25-moana-vpc-handoff-gate-20261205",
        "base_sha": "a" * 40,
        "worker_id": "x24-01",
        "role": "conditional-compute",
        "action": "compute",
        "publication_owner": "x48",
        "worker_git_push_allowed": False,
        "public_egress_allowed": False,
        "transport": {
            "mode": "vpc-private",
            "direction": "worker-to-x48",
            "source_id": "x24-01",
            "destination_id": "x48",
            "source_ip": "10.74.16.152",
            "destination_ip": "10.75.48.125",
            "route_verified": True,
        },
        "artifact": {
            "sha256": "b" * 64,
            "relative_path": "handoff/NS-25/result.tar",
        },
        "lease_epoch": 7,
        "lease_expires_at": "2026-12-06T00:00:00Z",
        "admission": {
            "open": True,
            "epoch": 7,
            "coordinator_id": "x48",
        },
        "resource_policy": {
            "sha256": POLICY_SHA,
            "cpu_psi_avg10_max_pct": 5.0,
            "io_psi_avg10_max_pct": 10.0,
            "root_free_min_bytes": 64 * 1024**3,
            "scratch_free_min_bytes": 64 * 1024**3,
            "shm_free_min_bytes": 256 * 1024**2,
            "max_active_leases": 2,
            "max_snapshot_age_seconds": 60,
        },
        "resource_snapshot": {
            "sampled_at": "2026-12-05T23:49:55Z",
            "cpu_psi_avg10_pct": 4.0,
            "io_psi_avg10_pct": 5.0,
            "root_free_bytes": 128 * 1024**3,
            "scratch_free_bytes": 256 * 1024**3,
            "shm_free_bytes": 512 * 1024**2,
            "active_leases": 0,
        },
    }


class MoanaVPCManifestTests(unittest.TestCase):
    def validate(self, manifest=None, **kwargs):
        return validate_manifest(
            manifest or valid_manifest(),
            now=NOW,
            expected_policy_sha256=POLICY_SHA,
            expected_vpc_cidrs=VPC_CIDRS,
            **kwargs,
        )

    def test_valid_x24_compute_handoff_is_accepted(self):
        result = self.validate()
        self.assertTrue(result["admitted"])
        self.assertEqual(result["worker_id"], "x24-01")
        self.assertEqual(result["publication_owner"], "x48")

    def test_all_four_pinned_roles_are_recognized(self):
        cases = [
            ("x24-01", "conditional-compute", "compute"),
            ("x24-02", "observer", "observe"),
            ("x24-i8g", "repository-observer", "repository-observe"),
            ("x24-original", "control-plane-witness", "witness"),
        ]
        for worker, role, action in cases:
            with self.subTest(worker=worker):
                manifest = valid_manifest()
                manifest.update(worker_id=worker, role=role, action=action)
                manifest["transport"]["source_id"] = worker
                result = self.validate(manifest)
                self.assertEqual(result["role"], role)

    def test_closed_admission_fails_closed(self):
        manifest = valid_manifest()
        manifest["admission"]["open"] = False
        with self.assertRaisesRegex(AdmissionError, "admission is closed"):
            self.validate(manifest)

    def test_observer_cannot_request_compute(self):
        manifest = valid_manifest()
        manifest.update(worker_id="x24-02", role="observer", action="compute")
        with self.assertRaisesRegex(AdmissionError, "action is not authorized"):
            self.validate(manifest)

    def test_role_cannot_be_reassigned(self):
        manifest = valid_manifest()
        manifest["role"] = "unrestricted-compute"
        with self.assertRaisesRegex(AdmissionError, "pinned role map"):
            self.validate(manifest)

    def test_x48_to_worker_and_worker_to_x48_directions_are_bound(self):
        manifest = valid_manifest()
        manifest["transport"].update(
            direction="x48-to-worker", source_id="x48", destination_id="x24-01"
        )
        self.assertTrue(self.validate(manifest)["admitted"])
        manifest["transport"]["destination_id"] = "x24-02"
        with self.assertRaisesRegex(AdmissionError, "endpoints do not match"):
            self.validate(manifest)

    def test_public_transport_is_rejected(self):
        manifest = valid_manifest()
        manifest["transport"]["destination_ip"] = "8.8.8.8"
        with self.assertRaisesRegex(AdmissionError, "private VPC"):
            self.validate(manifest)

    def test_private_address_outside_trusted_vpc_is_rejected(self):
        manifest = valid_manifest()
        manifest["transport"]["destination_ip"] = "192.168.1.10"
        with self.assertRaisesRegex(AdmissionError, "outside the trusted VPC"):
            self.validate(manifest)

    def test_unverified_route_is_rejected(self):
        manifest = valid_manifest()
        manifest["transport"]["route_verified"] = False
        with self.assertRaisesRegex(AdmissionError, "route has not been verified"):
            self.validate(manifest)

    def test_worker_cannot_push_or_use_public_egress(self):
        manifest = valid_manifest()
        manifest["worker_git_push_allowed"] = True
        with self.assertRaisesRegex(AdmissionError, "may not publish"):
            self.validate(manifest)
        manifest = valid_manifest()
        manifest["public_egress_allowed"] = True
        with self.assertRaisesRegex(AdmissionError, "public egress"):
            self.validate(manifest)

    def test_artifact_path_must_be_safe_relative_path(self):
        manifest = valid_manifest()
        manifest["artifact"]["relative_path"] = "../outside.tar"
        with self.assertRaisesRegex(AdmissionError, "safe relative path"):
            self.validate(manifest)

    def test_policy_hash_must_match_trusted_x48_policy(self):
        manifest = valid_manifest()
        manifest["resource_policy"]["sha256"] = "d" * 64
        with self.assertRaisesRegex(AdmissionError, "does not match"):
            self.validate(manifest)

    def test_expired_or_stale_receipts_are_rejected(self):
        manifest = valid_manifest()
        manifest["lease_expires_at"] = "2026-12-05T23:49:00Z"
        with self.assertRaisesRegex(AdmissionError, "lease has expired"):
            self.validate(manifest)
        manifest = valid_manifest()
        manifest["resource_snapshot"]["sampled_at"] = "2026-12-05T23:40:00Z"
        with self.assertRaisesRegex(AdmissionError, "snapshot is stale"):
            self.validate(manifest)

    def test_epoch_mismatch_is_rejected(self):
        manifest = valid_manifest()
        manifest["admission"]["epoch"] = 8
        with self.assertRaisesRegex(AdmissionError, "epochs differ"):
            self.validate(manifest)

    def test_cpu_io_and_disk_pressure_are_enforced(self):
        cases = [
            ("cpu_psi_avg10_pct", 6.0, "CPU pressure"),
            ("io_psi_avg10_pct", 11.0, "I/O pressure"),
            ("root_free_bytes", 1, "root free space"),
            ("scratch_free_bytes", 1, "scratch free space"),
            ("shm_free_bytes", 1, "shared-memory free space"),
            ("active_leases", 2, "active lease limit"),
        ]
        for key, value, message in cases:
            with self.subTest(key=key):
                manifest = valid_manifest()
                manifest["resource_snapshot"][key] = value
                with self.assertRaisesRegex(AdmissionError, message):
                    self.validate(manifest)

    def test_boolean_is_not_accepted_as_numeric_resource_value(self):
        manifest = valid_manifest()
        manifest["resource_snapshot"]["cpu_psi_avg10_pct"] = True
        with self.assertRaisesRegex(AdmissionError, "invalid resource_snapshot.cpu_psi"):
            self.validate(manifest)

    def test_nonfinite_policy_and_snapshot_psi_values_are_rejected(self):
        fields = [
            ("resource_policy", "cpu_psi_avg10_max_pct"),
            ("resource_policy", "io_psi_avg10_max_pct"),
            ("resource_snapshot", "cpu_psi_avg10_pct"),
            ("resource_snapshot", "io_psi_avg10_pct"),
        ]
        for section, key in fields:
            for value in (float("nan"), float("inf"), float("-inf")):
                with self.subTest(section=section, key=key, value=value):
                    manifest = valid_manifest()
                    manifest[section][key] = value
                    with self.assertRaises(AdmissionError):
                        self.validate(manifest)

    def test_non_utc_or_naive_time_is_rejected(self):
        manifest = valid_manifest()
        with self.assertRaisesRegex(AdmissionError, "now must be"):
            validate_manifest(
                manifest,
                now=datetime(2026, 12, 5, 23, 50),
                expected_policy_sha256=POLICY_SHA,
                expected_vpc_cidrs=VPC_CIDRS,
            )

    def test_policy_psi_limit_cannot_exceed_100(self):
        manifest = valid_manifest()
        manifest["resource_policy"]["cpu_psi_avg10_max_pct"] = 101
        with self.assertRaisesRegex(AdmissionError, "cannot exceed 100"):
            self.validate(manifest)


if __name__ == "__main__":
    unittest.main()
