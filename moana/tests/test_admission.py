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
        "cpu_busy_pct": 35,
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
            "route_verified": True,
            "network_path": "vpc-private",
            "public_ip_fallback_used": False,
            "cpu_busy_pct": 30 + index,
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
            "memory_available_pct_min": 20,
            "heartbeat_ttl_sec": 60,
            "cpu_quota_pct": 60,
            "memory_limit_pct": 70,
            "max_task_runtime_sec": 3600,
            "require_private_vpc": True,
            "require_same_vpc": True,
            "require_clean_workspace": True,
            "require_git_base_match": True,
            "allow_public_ip_fallback": False,
        },
        "workers": workers,
    }


class MoanaFleetAdmissionTests(unittest.TestCase):
    def test_four_healthy_private_workers_are_admitted(self):
        report = evaluate_manifest(valid_manifest(), minimum_workers=4)
        self.assertTrue(report["dispatch_permitted"])
        self.assertEqual(report["admitted_count"], 4)
        self.assertEqual(report["denied_workers"], {})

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
        self.assertTrue(report["dispatch_permitted"])
        self.assertEqual(report["admitted_count"], 3)
        self.assertIn("x24-02", report["denied_workers"])

    def test_public_ip_is_rejected(self):
        manifest = valid_manifest()
        manifest["workers"][0]["private_ip"] = "54.10.1.2"
        report = evaluate_manifest(manifest, minimum_workers=3)
        self.assertEqual(report["admitted_count"], 3)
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


    def test_minimum_workers_must_be_positive(self):
        with self.assertRaises(ValueError):
            evaluate_manifest(valid_manifest(), minimum_workers=0)

    def test_policy_cannot_expand_beyond_four_workers(self):
        manifest = valid_manifest()
        manifest["policy"]["max_workers"] = 5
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


if __name__ == "__main__":
    unittest.main()
