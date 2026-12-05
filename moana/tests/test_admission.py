import copy
import unittest

from moana.fleet.admission import evaluate_manifest


def valid_manifest():
    hub = {
        "name": "x48",
        "role": "coordinator",
        "status": "online",
        "device_id": "hub-device",
        "private_ip": "10.20.0.10",
        "vpc_id": "vpc-test",
        "region": "us-east-1",
        "availability_zone": "us-east-1a",
        "cpu_busy_pct": 35,
        "cpu_psi_some_avg10_pct": 0.5,
        "io_psi_some_avg10_pct": 0.5,
        "io_psi_full_avg10_pct": 0.2,
        "d_state_processes": 0,
        "root_disk_used_pct": 60,
        "scratch_free_gib": 64,
        "memory_available_pct": 55,
        "heartbeat_age_sec": 5,
        "workspace_clean": True,
        "git_main_sha": "abc123",
    }
    workers = []
    for index in range(1, 5):
        workers.append({
            "slot": f"x24-0{index}",
            "status": "online",
            "device_id": f"worker-{index}",
            "private_ip": f"10.20.1.{index}",
            "vpc_id": "vpc-test",
            "region": "us-east-1",
            "availability_zone": "us-east-1a",
            "route_verified": True,
            "network_path": "vpc-private",
            "public_ip_fallback_used": False,
            "route_attestation": {
                "receipt_sha256": "a" * 64,
                "same_vpc": True,
                "same_region": True,
                "same_az": True,
                "direct_private_ip": True,
                "bidirectional": True,
                "nat_gateway": False,
                "cross_vpc": False,
                "internet_gateway": False,
                "cross_az": False,
                "cross_region": False,
                "public_ip_fallback": False,
                "estimated_egress_usd_per_gb": 0,
            },
            "cpu_busy_pct": 30 + index,
            "cpu_psi_some_avg10_pct": 0.5,
            "io_psi_some_avg10_pct": 0.5,
            "io_psi_full_avg10_pct": 0.2,
            "d_state_processes": 0,
            "root_disk_used_pct": 60,
            "scratch_free_gib": 64,
            "memory_available_pct": 50,
            "heartbeat_age_sec": 10,
            "active_jobs": 0,
            "workspace_clean": True,
            "branch": f"worker/slot-{index}",
            "git_base_sha": "abc123",
            "capabilities": ["proof-audit"],
        })
    return {
        "schema_version": 1,
        "hub": hub,
        "policy": {
            "max_workers": 4,
            "max_parallel_jobs_per_worker": 1,
            "hub_cpu_busy_pct_max": 75,
            "worker_cpu_busy_pct_max": 70,
            "cpu_psi_some_avg10_pct_max": 5,
            "io_psi_some_avg10_pct_max": 5,
            "io_psi_full_avg10_pct_max": 5,
            "d_state_processes_max": 0,
            "root_disk_used_pct_max": 85,
            "scratch_free_gib_min": 32,
            "memory_available_pct_min": 20,
            "heartbeat_ttl_sec": 60,
            "cpu_quota_pct": 60,
            "memory_limit_pct": 70,
            "max_task_runtime_sec": 3600,
            "require_private_vpc": True,
            "require_same_vpc": True,
            "require_same_az_private_path": True,
            "require_clean_workspace": True,
            "require_git_base_match": True,
            "allow_public_ip_fallback": False,
        },
        "workers": workers,
    }


class MoanaFleetAdmissionTests(unittest.TestCase):
    def test_four_healthy_private_workers_pass_preflight_but_cannot_dispatch(self):
        report = evaluate_manifest(valid_manifest(), minimum_workers=4)
        self.assertTrue(report["preflight_passed"])
        self.assertTrue(report["minimum_workers_met"])
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(report["dispatch_authority"], "none")
        self.assertIn("fenced_worker_lease_required", report["dispatch_blockers"])
        self.assertEqual(report["preflight_eligible_count"], 4)
        self.assertEqual(report["admitted_count"], 0)
        self.assertEqual(report["admitted_workers"], [])
        self.assertEqual(report["denied_workers"], {})

    def test_manifest_cannot_self_authorize_with_dispatch_or_lease_fields(self):
        manifest = valid_manifest()
        manifest["policy"]["dispatch_enabled"] = True
        manifest["policy"]["operator_approval"] = True
        manifest["lease"] = {"lease_id": "self-reported", "fenced": True}
        report = evaluate_manifest(manifest, minimum_workers=4)
        self.assertTrue(report["preflight_passed"])
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(report["admitted_count"], 0)
        self.assertEqual(report["dispatch_authority"], "none")

    def test_unverified_example_fails_closed(self):
        import json
        from pathlib import Path

        manifest_path = Path(__file__).parents[1] / "fleet" / "fleet.example.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        report = evaluate_manifest(manifest, minimum_workers=1)
        self.assertFalse(report["ready"])
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(report["admitted_count"], 0)

    def test_high_hub_cpu_blocks_every_worker(self):
        manifest = valid_manifest()
        manifest["hub"]["cpu_busy_pct"] = 99
        report = evaluate_manifest(manifest, minimum_workers=1)
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(report["admitted_count"], 0)

    def test_high_worker_cpu_denies_only_that_worker(self):
        manifest = valid_manifest()
        manifest["workers"][1]["cpu_busy_pct"] = 99
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertTrue(report["preflight_passed"])
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(report["preflight_eligible_count"], 3)
        self.assertEqual(report["admitted_count"], 0)
        self.assertIn("x24-02", report["denied_workers"])

    def test_public_ip_is_rejected(self):
        manifest = valid_manifest()
        manifest["workers"][0]["private_ip"] = "54.10.1.2"
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertEqual(report["preflight_eligible_count"], 3)
        self.assertEqual(report["admitted_count"], 0)
        self.assertIn("worker_private_vpc_ip_missing_or_invalid", report["denied_workers"]["x24-01"])

    def test_vpc_mismatch_is_rejected(self):
        manifest = valid_manifest()
        manifest["workers"][0]["vpc_id"] = "vpc-other"
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertIn("worker_vpc_mismatch", report["denied_workers"]["x24-01"])

    def test_unverified_route_and_public_fallback_are_rejected(self):
        manifest = valid_manifest()
        manifest["workers"][0]["route_verified"] = False
        manifest["workers"][1]["public_ip_fallback_used"] = True
        report = evaluate_manifest(manifest, minimum_workers=2)
        self.assertIn("private_vpc_route_not_verified", report["denied_workers"]["x24-01"])
        self.assertIn("public_ip_fallback_forbidden", report["denied_workers"]["x24-02"])

    def test_stale_heartbeat_and_dirty_workspace_are_rejected(self):
        manifest = valid_manifest()
        manifest["workers"][0]["heartbeat_age_sec"] = 120
        manifest["workers"][1]["workspace_clean"] = False
        report = evaluate_manifest(manifest, minimum_workers=2)
        self.assertIn("worker_heartbeat_stale_or_unknown", report["denied_workers"]["x24-01"])
        self.assertIn("worker_workspace_not_clean", report["denied_workers"]["x24-02"])

    def test_active_job_and_stale_git_base_are_rejected(self):
        manifest = valid_manifest()
        manifest["workers"][0]["active_jobs"] = 1
        manifest["workers"][1]["git_base_sha"] = "stale"
        report = evaluate_manifest(manifest, minimum_workers=2)
        self.assertIn("worker_job_slot_unavailable", report["denied_workers"]["x24-01"])
        self.assertIn("worker_git_base_mismatch", report["denied_workers"]["x24-02"])

    def test_memory_reserve_is_enforced(self):
        manifest = valid_manifest()
        manifest["workers"][0]["memory_available_pct"] = 5
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertIn("worker_memory_reserve_insufficient_or_unknown", report["denied_workers"]["x24-01"])

    def test_more_than_four_workers_is_rejected(self):
        manifest = valid_manifest()
        manifest["workers"].append(copy.deepcopy(manifest["workers"][0]))
        with self.assertRaises(ValueError):
            evaluate_manifest(manifest)

    def test_duplicate_slots_are_rejected(self):
        manifest = valid_manifest()
        manifest["workers"][1]["slot"] = manifest["workers"][0]["slot"]
        with self.assertRaises(ValueError):
            evaluate_manifest(manifest)

    def test_duplicate_device_ids_are_rejected_from_preflight_candidates(self):
        manifest = valid_manifest()
        manifest["workers"][1]["device_id"] = manifest["workers"][0]["device_id"]
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(report["preflight_eligible_count"], 3)
        self.assertEqual(report["admitted_count"], 0)
        self.assertIn("worker_device_identity_duplicate", report["denied_workers"]["x24-02"])

    def test_duplicate_private_ips_are_rejected_from_preflight_candidates(self):
        manifest = valid_manifest()
        manifest["workers"][1]["private_ip"] = manifest["workers"][0]["private_ip"]
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertFalse(report["dispatch_permitted"])
        self.assertEqual(report["preflight_eligible_count"], 3)
        self.assertEqual(report["admitted_count"], 0)
        self.assertIn("worker_private_ip_duplicate", report["denied_workers"]["x24-02"])

    def test_worker_cannot_reuse_hub_device_or_ip(self):
        manifest = valid_manifest()
        manifest["workers"][0]["device_id"] = manifest["hub"]["device_id"]
        manifest["workers"][1]["private_ip"] = manifest["hub"]["private_ip"]
        report = evaluate_manifest(manifest, minimum_workers=2)
        self.assertIn("worker_device_identity_duplicate", report["denied_workers"]["x24-01"])
        self.assertIn("worker_private_ip_duplicate", report["denied_workers"]["x24-02"])

    def test_minimum_workers_must_be_positive(self):
        with self.assertRaises(ValueError):
            evaluate_manifest(valid_manifest(), minimum_workers=0)

    def test_policy_cannot_expand_beyond_four_workers(self):
        manifest = valid_manifest()
        manifest["policy"]["max_workers"] = 5
        with self.assertRaises(ValueError):
            evaluate_manifest(manifest)

    def test_policy_percentages_reject_nan_infinity_strings_and_booleans(self):
        for value in (float("nan"), float("inf"), "75", True, -1, 101):
            with self.subTest(value=value):
                manifest = valid_manifest()
                manifest["policy"]["hub_cpu_busy_pct_max"] = value
                with self.assertRaises(ValueError):
                    evaluate_manifest(manifest)

    def test_policy_cannot_disable_private_route_or_workspace_gates(self):
        for field, value in (
            ("require_private_vpc", False),
            ("require_same_vpc", False),
            ("require_same_az_private_path", False),
            ("require_clean_workspace", False),
            ("require_git_base_match", False),
            ("allow_public_ip_fallback", True),
        ):
            with self.subTest(field=field):
                manifest = valid_manifest()
                manifest["policy"][field] = value
                with self.assertRaises(ValueError):
                    evaluate_manifest(manifest)

    def test_policy_ttl_and_job_limits_require_positive_integers(self):
        for field, value in (
            ("heartbeat_ttl_sec", 60.0),
            ("heartbeat_ttl_sec", True),
            ("max_parallel_jobs_per_worker", 2),
            ("max_parallel_jobs_per_worker", True),
            ("max_task_runtime_sec", 0),
        ):
            with self.subTest(field=field, value=value):
                manifest = valid_manifest()
                manifest["policy"][field] = value
                with self.assertRaises(ValueError):
                    evaluate_manifest(manifest)

    def test_max_workers_rejects_boolean_and_numeric_string(self):
        for value in (True, "4"):
            with self.subTest(value=value):
                manifest = valid_manifest()
                manifest["policy"]["max_workers"] = value
                with self.assertRaises(ValueError):
                    evaluate_manifest(manifest)

    def test_minimum_workers_rejects_boolean(self):
        with self.assertRaises(ValueError):
            evaluate_manifest(valid_manifest(), minimum_workers=True)

    def test_worker_slot_must_be_nonempty_string(self):
        manifest = valid_manifest()
        manifest["workers"][0]["slot"] = {"slot": "x24-01"}
        with self.assertRaises(ValueError):
            evaluate_manifest(manifest)


    def test_schema_version_and_minimum_workers_reject_boolean_integers(self):
        manifest = valid_manifest()
        manifest["schema_version"] = True
        with self.assertRaises(ValueError):
            evaluate_manifest(manifest)
        with self.assertRaises(ValueError):
            evaluate_manifest(valid_manifest(), minimum_workers=True)

    def test_policy_rejects_boolean_and_coercible_numeric_values(self):
        cases = (
            ("max_workers", 4.9),
            ("max_workers", True),
            ("max_parallel_jobs_per_worker", 1.0),
            ("heartbeat_ttl_sec", True),
            ("max_task_runtime_sec", "3600"),
            ("hub_cpu_busy_pct_max", "75"),
            ("worker_cpu_busy_pct_max", 70.0 + 1j),
            ("memory_available_pct_min", False),
            ("cpu_quota_pct", True),
            ("memory_limit_pct", "70"),
        )
        for field, value in cases:
            with self.subTest(field=field, value=value):
                manifest = valid_manifest()
                manifest["policy"][field] = value
                with self.assertRaises(ValueError):
                    evaluate_manifest(manifest)

    def test_policy_security_flags_must_be_exact_booleans_and_safe(self):
        for field, value in (
            ("require_private_vpc", "false"),
            ("require_same_vpc", 1),
            ("require_clean_workspace", False),
            ("require_git_base_match", None),
            ("allow_public_ip_fallback", True),
        ):
            with self.subTest(field=field, value=value):
                manifest = valid_manifest()
                manifest["policy"][field] = value
                with self.assertRaises(ValueError):
                    evaluate_manifest(manifest)

    def test_unrepresentably_large_policy_percentage_fails_closed(self):
        manifest = valid_manifest()
        manifest["policy"]["hub_cpu_busy_pct_max"] = 10 ** 10000
        with self.assertRaises(ValueError):
            evaluate_manifest(manifest)

    def test_unrepresentably_large_runtime_telemetry_is_denied_not_raised(self):
        manifest = valid_manifest()
        manifest["hub"]["cpu_busy_pct"] = 10 ** 10000
        manifest["hub"]["heartbeat_age_sec"] = 10 ** 10000
        report = evaluate_manifest(manifest)
        self.assertFalse(report["dispatch_permitted"])
        self.assertIn("hub_cpu_budget_exceeded_or_unknown", report["hub_denied_reasons"])
        self.assertIn("hub_heartbeat_stale_or_unknown", report["hub_denied_reasons"])

    def test_missing_required_policy_field_fails_closed(self):
        manifest = valid_manifest()
        del manifest["policy"]["heartbeat_ttl_sec"]
        with self.assertRaises(ValueError):
            evaluate_manifest(manifest)


    def test_cross_az_worker_is_rejected_even_inside_same_vpc(self):
        manifest = valid_manifest()
        manifest["workers"][0]["availability_zone"] = "us-east-1b"
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertIn(
            "worker_availability_zone_mismatch",
            report["denied_workers"]["x24-01"],
        )
        self.assertEqual(report["admitted_count"], 0)

    def test_cross_region_worker_is_rejected(self):
        manifest = valid_manifest()
        manifest["workers"][0]["region"] = "us-west-2"
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertIn("worker_region_mismatch", report["denied_workers"]["x24-01"])

    def test_missing_or_malformed_route_receipt_is_rejected(self):
        manifest = valid_manifest()
        manifest["workers"][0]["route_attestation"] = None
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertIn(
            "private_route_attestation_missing_or_invalid",
            report["denied_workers"]["x24-01"],
        )

        manifest = valid_manifest()
        manifest["workers"][0]["route_attestation"]["receipt_sha256"] = "not-a-digest"
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertIn(
            "private_route_receipt_hash_missing_or_invalid",
            report["denied_workers"]["x24-01"],
        )

    def test_nat_gateway_internet_gateway_and_public_fallback_are_rejected(self):
        manifest = valid_manifest()
        attestation = manifest["workers"][0]["route_attestation"]
        attestation["nat_gateway"] = True
        attestation["internet_gateway"] = True
        attestation["public_ip_fallback"] = True
        report = evaluate_manifest(manifest, minimum_workers=3)
        reasons = report["denied_workers"]["x24-01"]
        self.assertIn("private_route_nat_gateway_forbidden", reasons)
        self.assertIn("private_route_internet_gateway_forbidden", reasons)
        self.assertIn("private_route_public_ip_fallback_forbidden", reasons)

    def test_cross_az_and_cross_region_route_claims_are_rejected(self):
        manifest = valid_manifest()
        attestation = manifest["workers"][0]["route_attestation"]
        attestation["cross_vpc"] = True
        attestation["cross_az"] = True
        attestation["cross_region"] = True
        report = evaluate_manifest(manifest, minimum_workers=3)
        reasons = report["denied_workers"]["x24-01"]
        self.assertIn("private_route_cross_vpc_forbidden", reasons)
        self.assertIn("private_route_cross_az_forbidden", reasons)
        self.assertIn("private_route_cross_region_forbidden", reasons)

    def test_nonzero_or_unknown_egress_cost_is_rejected(self):
        for value in (0.01, None, True, float("nan"), float("inf")):
            with self.subTest(value=value):
                manifest = valid_manifest()
                manifest["workers"][0]["route_attestation"][
                    "estimated_egress_usd_per_gb"
                ] = value
                report = evaluate_manifest(manifest, minimum_workers=3)
                self.assertIn(
                    "private_route_nonzero_or_unknown_egress_cost",
                    report["denied_workers"]["x24-01"],
                )

    def test_hub_requires_region_and_availability_zone(self):
        manifest = valid_manifest()
        manifest["hub"]["availability_zone"] = None
        report = evaluate_manifest(manifest, minimum_workers=1)
        self.assertIn("hub_availability_zone_missing", report["hub_denied_reasons"])
        self.assertEqual(report["admitted_count"], 0)

    def test_route_attestation_flags_must_be_exact_booleans(self):
        manifest = valid_manifest()
        manifest["workers"][0]["route_attestation"]["same_az"] = 1
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertIn(
            "private_route_same_az_not_verified",
            report["denied_workers"]["x24-01"],
        )

        manifest = valid_manifest()
        manifest["workers"][0]["route_attestation"]["bidirectional"] = False
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertIn(
            "private_route_bidirectional_not_verified",
            report["denied_workers"]["x24-01"],
        )


    def test_high_hub_io_pressure_blocks_every_worker(self):
        manifest = valid_manifest()
        manifest["hub"]["io_psi_some_avg10_pct"] = 5.01
        report = evaluate_manifest(manifest, minimum_workers=1)
        self.assertIn("hub_io_psi_some_avg10_pct_exceeded_or_unknown", report["hub_denied_reasons"])
        self.assertEqual(report["preflight_eligible_count"], 0)

    def test_high_worker_io_pressure_denies_only_that_worker(self):
        manifest = valid_manifest()
        manifest["workers"][1]["io_psi_full_avg10_pct"] = 5.01
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertEqual(report["preflight_eligible_count"], 3)
        self.assertIn("worker_io_psi_full_avg10_pct_exceeded_or_unknown", report["denied_workers"]["x24-02"])

    def test_root_disk_threshold_blocks_hub_and_worker(self):
        manifest = valid_manifest()
        manifest["hub"]["root_disk_used_pct"] = 85.01
        manifest["workers"][0]["root_disk_used_pct"] = 85.01
        report = evaluate_manifest(manifest, minimum_workers=1)
        self.assertIn("hub_root_disk_used_pct_exceeded_or_unknown", report["hub_denied_reasons"])
        self.assertEqual(report["preflight_eligible_count"], 0)

    def test_low_persistent_scratch_denies_only_worker(self):
        manifest = valid_manifest()
        manifest["workers"][2]["scratch_free_gib"] = 31.99
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertEqual(report["preflight_eligible_count"], 3)
        self.assertIn("worker_scratch_free_gib_below_minimum_or_unknown", report["denied_workers"]["x24-03"])

    def test_d_state_processes_block_hub_or_worker(self):
        manifest = valid_manifest()
        manifest["workers"][0]["d_state_processes"] = 1
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertIn("worker_d_state_processes_exceeded_or_unknown", report["denied_workers"]["x24-01"])
        manifest = valid_manifest()
        manifest["hub"]["d_state_processes"] = 1
        report = evaluate_manifest(manifest, minimum_workers=1)
        self.assertIn("hub_d_state_processes_exceeded_or_unknown", report["hub_denied_reasons"])

    def test_missing_resource_telemetry_fails_closed(self):
        manifest = valid_manifest()
        for field in ("cpu_psi_some_avg10_pct", "io_psi_some_avg10_pct",
                      "io_psi_full_avg10_pct", "d_state_processes",
                      "root_disk_used_pct", "scratch_free_gib"):
            manifest["workers"][0][field] = None
        report = evaluate_manifest(manifest, minimum_workers=3)
        reasons = report["denied_workers"]["x24-01"]
        self.assertIn("worker_cpu_psi_some_avg10_pct_exceeded_or_unknown", reasons)
        self.assertIn("worker_io_psi_some_avg10_pct_exceeded_or_unknown", reasons)
        self.assertIn("worker_io_psi_full_avg10_pct_exceeded_or_unknown", reasons)
        self.assertIn("worker_d_state_processes_exceeded_or_unknown", reasons)
        self.assertIn("worker_root_disk_used_pct_exceeded_or_unknown", reasons)
        self.assertIn("worker_scratch_free_gib_below_minimum_or_unknown", reasons)

    def test_resource_policy_cannot_be_weakened_or_malformed(self):
        invalid = (
            ("cpu_psi_some_avg10_pct_max", 5.01),
            ("io_psi_some_avg10_pct_max", float("nan")),
            ("io_psi_full_avg10_pct_max", True),
            ("root_disk_used_pct_max", 85.01),
            ("d_state_processes_max", 1),
            ("d_state_processes_max", True),
            ("scratch_free_gib_min", 31.99),
            ("scratch_free_gib_min", "32"),
        )
        for field, value in invalid:
            with self.subTest(field=field, value=value):
                manifest = valid_manifest()
                manifest["policy"][field] = value
                with self.assertRaises(ValueError):
                    evaluate_manifest(manifest)


if __name__ == "__main__":
    unittest.main()
