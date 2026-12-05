import base64
import unittest
from datetime import datetime, timezone

import importlib.util
import sys
from pathlib import Path

MODULE_PATH = (Path(__file__).resolve().parents[1] / "tools"
               / "moana_x24_fleet" / "validate_enrollment_receipt_v93.py")
SPEC = importlib.util.spec_from_file_location("moana_enrollment_v93", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)
AdmissionPolicy = MODULE.AdmissionPolicy
validate_enrollment_receipt = MODULE.validate_enrollment_receipt


HASH_A = "a" * 64
HASH_B = "b" * 64
HASH_C = "c" * 64
HASH_D = "d" * 64
HASH_E = "e" * 64
HASH_F = "f" * 64
INSTANCE = "i-0123456789abcdef0"


def policy(**overrides):
    values = dict(
        min_scratch_free_bytes=10 * 1024**3,
        max_io_psi_some_avg10=10.0,
        max_io_psi_full_avg10=1.0,
        max_cpu_busy_pct_5m=85.0,
        max_d_state_processes=0,
        max_load_per_cpu=0.8,
        require_same_az=True,
        allow_cross_az_data_transfer=False,
        allowed_tracker_endpoints=("https://moana.internal",),
        min_available_memory_bytes=32 * 1024**3,
        max_root_used_percent=85.0,
        max_cpu_psi_some_avg10=5.0,
        max_telemetry_age_seconds=15.0,
    )
    values.update(overrides)
    return AdmissionPolicy(**values)


def roster(role="x24-compute", worker_id="x24-01", az="use1-az1"):
    return {
        "roster_sha256": HASH_A,
        "coordinator": {
            "worker_id": "x48-coordinator",
            "availability_zone_id": "use1-az1",
        },
        "workers": {
            worker_id: {
                "provider_instance_id": INSTANCE,
                "role": role,
                "architecture": "aarch64",
                "region": "us-east-1",
                "availability_zone_id": az,
                "role_certificate_sha256": HASH_B,
            }
        },
    }


def receipt(role="x24-compute", worker_id="x24-01", az="use1-az1"):
    return {
        "schema_version": "moana.worker-enrollment.v93",
        "worker": {
            "worker_id": worker_id,
            "role": role,
            "architecture": "aarch64",
            "hostname": worker_id,
        },
        "role_binding": {
            "roster_sha256": HASH_A,
            "role_certificate_sha256": HASH_B,
            "not_before": "2025-01-01T00:00:00Z",
            "not_after": "2099-01-01T00:00:00Z",
        },
        "provider_identity": {
            "provider": "aws",
            "instance_id": INSTANCE,
            "region": "us-east-1",
            "availability_zone_id": az,
            "vpc_id": "vpc-01234567",
            "subnet_id": "subnet-01234567",
            "private_ip": "10.0.0.10",
            "metadata_document_sha256": HASH_C,
        },
        "network": {
            "route_mode": "vpc-peering",
            "route_table_id": "rtb-01234567",
            "route_target_id": "pcx-01234567",
            "route_receipt_sha256": HASH_D,
            "private_route_verified": True,
            "same_az_as_coordinator": az == "use1-az1",
            "cross_az_data_transfer_approved": False,
        },
        "health": {
            "scratch_free_bytes": 20 * 1024**3,
            "memory_total_bytes": 128 * 1024**3,
            "memory_available_bytes": 64 * 1024**3,
            "root_used_percent": 20.0,
            "cpu_psi_some_avg10": 0.1,
            "io_psi_some_avg10": 0.1,
            "io_psi_full_avg10": 0.0,
            "cpu_busy_pct_5m": 25.0,
            "d_state_processes": 0,
            "load_1m": 12.0,
            "cpu_count": 96,
            "telemetry_captured_at": "2026-12-05T00:00:00Z",
        },
        "lease": {
            "tracker_endpoint": "https://moana.internal",
            "tracker_reachable": True,
            "lease_id": "lease-123",
            "lease_expires_at": "2099-01-01T00:00:00Z",
            "lease_signature_sha256": HASH_E,
        },
        "signature": {
            "algorithm": "ed25519",
            "key_id": "moana-root-v1",
            "signature_base64": base64.b64encode(b"x" * 64).decode("ascii"),
            "signed_payload_sha256": HASH_F,
        },
    }


def verifiers():
    return dict(
        verify_receipt_signature=lambda receipt, roster: True,
        verify_provider_identity=lambda identity, pinned: True,
        verify_private_route=lambda network, identity, roster: True,
        verify_lease=lambda lease, worker_id, roster: True,
        now=datetime(2026, 12, 5, tzinfo=timezone.utc),
    )


class EnrollmentGuardTests(unittest.TestCase):
    def check(self, r=None, p=None, pol=None, **kwargs):
        return validate_enrollment_receipt(
            r or receipt(), p or roster(), pol or policy(), **kwargs
        )

    def test_valid_compute_worker_is_admitted(self):
        result = self.check(**verifiers())
        self.assertTrue(result.admitted, result.reasons)
        self.assertTrue(result.dispatchable)
        self.assertFalse(result.coordinator)
        self.assertEqual(result.reasons, ())

    def test_x48_four_x24_policy_uses_strict_fleet_caps(self):
        p = AdmissionPolicy.x48_four_x24(("https://moana.internal",))
        self.assertEqual(p.min_scratch_free_bytes, 128 * 1024**3)
        self.assertEqual(p.min_available_memory_bytes, 32 * 1024**3)
        self.assertEqual(p.max_root_used_percent, 85.0)
        self.assertEqual(p.max_cpu_psi_some_avg10, 5.0)
        self.assertEqual(p.max_io_psi_some_avg10, 5.0)
        self.assertEqual(p.max_io_psi_full_avg10, 5.0)
        self.assertEqual(p.max_load_per_cpu, 0.5)
        self.assertEqual(p.max_telemetry_age_seconds, 15.0)
        self.assertEqual(p.max_d_state_processes, 0)
        self.assertTrue(p.require_same_az)
        self.assertFalse(p.allow_cross_az_data_transfer)

    def test_missing_trusted_verifiers_fail_closed(self):
        r = receipt()
        r["signature_verified"] = True  # deliberately untrusted boolean
        result = self.check(r=r)
        self.assertFalse(result.admitted)
        self.assertFalse(result.dispatchable)
        self.assertIn("unexpected_fields:receipt", result.reasons)
        self.assertIn("trusted_verifier_missing:receipt_signature", result.reasons)
        self.assertIn("trusted_verifier_missing:provider_identity", result.reasons)
        self.assertIn("trusted_verifier_missing:private_route", result.reasons)
        self.assertIn("trusted_verifier_missing:lease", result.reasons)

    def test_unknown_worker_fields_are_rejected(self):
        r = receipt()
        r["worker"]["untrusted_override"] = True
        result = self.check(r=r, **verifiers())
        self.assertFalse(result.admitted)
        self.assertIn("unexpected_fields:worker", result.reasons)

    def test_role_must_match_pinned_roster(self):
        r = receipt(role="x24-observer")
        result = self.check(r=r, **verifiers())
        self.assertFalse(result.admitted)
        self.assertIn("pinned_role_mismatch", result.reasons)

    def test_provider_instance_must_match_roster(self):
        r = receipt()
        r["provider_identity"]["instance_id"] = "i-fffffffffffffffff"
        result = self.check(r=r, **verifiers())
        self.assertFalse(result.admitted)
        self.assertIn("provider_instance_id_mismatch", result.reasons)

    def test_cross_az_requires_explicit_policy_and_receipt(self):
        r = receipt(az="use1-az2")
        p = roster(az="use1-az2")
        result = self.check(r=r, p=p, **verifiers())
        self.assertFalse(result.admitted)
        self.assertIn("same_az_required", result.reasons)
        self.assertIn("cross_az_transfer_not_approved", result.reasons)

    def test_cross_az_approval_must_be_in_policy_too(self):
        r = receipt(az="use1-az2")
        p = roster(az="use1-az2")
        r["network"]["cross_az_data_transfer_approved"] = True
        result = self.check(r=r, p=p, **verifiers())
        self.assertFalse(result.admitted)
        self.assertIn("same_az_required", result.reasons)

    def test_scratch_floor(self):
        r = receipt()
        r["health"]["scratch_free_bytes"] = 1
        result = self.check(r=r, **verifiers())
        self.assertIn("scratch_below_admission_floor", result.reasons)

    def test_io_pressure(self):
        r = receipt()
        r["health"]["io_psi_full_avg10"] = 5.0
        result = self.check(r=r, **verifiers())
        self.assertIn("io_psi_full_above_limit", result.reasons)

    def test_cpu_pressure(self):
        r = receipt()
        r["health"]["cpu_busy_pct_5m"] = 99.0
        result = self.check(r=r, **verifiers())
        self.assertIn("cpu_busy_above_limit", result.reasons)

    def test_d_state_saturation(self):
        r = receipt()
        r["health"]["d_state_processes"] = 1
        result = self.check(r=r, **verifiers())
        self.assertIn("d_state_processes_above_limit", result.reasons)

    def test_memory_reserve(self):
        r = receipt()
        r["health"]["memory_available_bytes"] = 32 * 1024**3 - 1
        result = self.check(r=r, **verifiers())
        self.assertIn("memory_below_admission_floor", result.reasons)

    def test_available_memory_cannot_exceed_total_memory(self):
        r = receipt()
        r["health"]["memory_available_bytes"] = 129 * 1024**3
        result = self.check(r=r, **verifiers())
        self.assertIn("memory_available_exceeds_total", result.reasons)

    def test_missing_total_memory_fails_closed(self):
        r = receipt()
        del r["health"]["memory_total_bytes"]
        result = self.check(r=r, **verifiers())
        self.assertIn("memory_total_invalid", result.reasons)

    def test_root_filesystem_limit(self):
        r = receipt()
        r["health"]["root_used_percent"] = 85.01
        result = self.check(r=r, **verifiers())
        self.assertIn("root_usage_above_limit", result.reasons)

    def test_cpu_psi_limit(self):
        r = receipt()
        r["health"]["cpu_psi_some_avg10"] = 5.01
        result = self.check(r=r, **verifiers())
        self.assertIn("cpu_psi_above_limit", result.reasons)

    def test_stale_telemetry_is_rejected(self):
        r = receipt()
        r["health"]["telemetry_captured_at"] = "2026-12-04T23:59:44Z"
        result = self.check(r=r, **verifiers())
        self.assertIn("telemetry_stale", result.reasons)

    def test_future_telemetry_is_rejected(self):
        r = receipt()
        r["health"]["telemetry_captured_at"] = "2026-12-05T00:00:01Z"
        result = self.check(r=r, **verifiers())
        self.assertIn("telemetry_from_future", result.reasons)

    def test_invalid_telemetry_timestamp_is_rejected(self):
        r = receipt()
        r["health"]["telemetry_captured_at"] = "2026-12-05T00:00:00"
        result = self.check(r=r, **verifiers())
        self.assertIn("telemetry_timestamp_invalid", result.reasons)

    def test_nonfinite_health_metrics_are_rejected(self):
        cases = (
            ("root_used_percent", float("nan"), "root_usage_above_limit"),
            ("cpu_psi_some_avg10", float("inf"), "cpu_psi_above_limit"),
            ("io_psi_some_avg10", float("nan"), "io_psi_some_above_limit"),
            ("io_psi_full_avg10", float("inf"), "io_psi_full_above_limit"),
            ("cpu_busy_pct_5m", float("nan"), "cpu_busy_above_limit"),
            ("load_1m", float("nan"), "load_per_cpu_above_limit"),
            ("load_1m", 10**1000, "load_per_cpu_above_limit"),
        )
        for field, value, reason in cases:
            with self.subTest(field=field):
                r = receipt()
                r["health"][field] = value
                result = self.check(r=r, **verifiers())
                self.assertIn(reason, result.reasons)

    def test_all_new_health_thresholds_are_inclusive(self):
        r = receipt()
        h = r["health"]
        h["scratch_free_bytes"] = 10 * 1024**3
        h["memory_available_bytes"] = 32 * 1024**3
        h["root_used_percent"] = 85.0
        h["cpu_psi_some_avg10"] = 5.0
        h["io_psi_some_avg10"] = 10.0
        h["io_psi_full_avg10"] = 1.0
        h["cpu_busy_pct_5m"] = 85.0
        h["load_1m"] = 76.8
        h["cpu_count"] = 96
        h["telemetry_captured_at"] = "2026-12-04T23:59:45Z"
        result = self.check(r=r, **verifiers())
        self.assertTrue(result.admitted, result.reasons)

    def test_expired_lease(self):
        r = receipt()
        r["lease"]["lease_expires_at"] = "2026-12-04T00:00:00Z"
        result = self.check(r=r, **verifiers())
        self.assertIn("lease_expired_or_invalid", result.reasons)

    def test_route_boolean_is_not_a_trusted_route_verification(self):
        result = self.check(
            verify_receipt_signature=lambda *_: True,
            verify_provider_identity=lambda *_: True,
            verify_lease=lambda *_: True,
            now=datetime(2026, 12, 5, tzinfo=timezone.utc),
        )
        self.assertFalse(result.admitted)
        self.assertIn("trusted_verifier_missing:private_route", result.reasons)

    def test_observer_can_be_enrolled_but_not_dispatched(self):
        r = receipt(role="x24-observer")
        p = roster(role="x24-observer")
        result = self.check(r=r, p=p, **verifiers())
        self.assertTrue(result.admitted, result.reasons)
        self.assertFalse(result.dispatchable)

    def test_control_plane_is_never_a_compute_worker(self):
        r = receipt(role="control-plane")
        p = roster(role="control-plane")
        result = self.check(r=r, p=p, **verifiers())
        self.assertTrue(result.admitted, result.reasons)
        self.assertFalse(result.dispatchable)

    def test_roster_hash_mismatch(self):
        r = receipt()
        r["role_binding"]["roster_sha256"] = HASH_F
        result = self.check(r=r, **verifiers())
        self.assertIn("pinned_roster_hash_mismatch", result.reasons)

    def test_bad_signature_encoding(self):
        r = receipt()
        r["signature"]["signature_base64"] = "not-base64!"
        result = self.check(r=r, **verifiers())
        self.assertIn("signature_encoding_invalid", result.reasons)

    def test_tracker_endpoint_must_be_allowlisted(self):
        r = receipt()
        r["lease"]["tracker_endpoint"] = "https://public.example"
        result = self.check(r=r, **verifiers())
        self.assertIn("tracker_endpoint_not_allowlisted", result.reasons)

    def test_failed_provider_verifier_blocks_admission(self):
        kwargs = verifiers()
        kwargs["verify_provider_identity"] = lambda *_: False
        result = self.check(**kwargs)
        self.assertFalse(result.admitted)
        self.assertIn("trusted_verification_failed:provider_identity", result.reasons)


if __name__ == "__main__":
    unittest.main()
