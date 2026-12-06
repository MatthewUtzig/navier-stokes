import unittest
import tempfile
from collections import namedtuple
from pathlib import Path
from unittest.mock import patch

from resource_governor import (
    assess_snapshot,
    build_advice,
    _mount_type_for,
    collect_local_snapshot,
    cpu_utilization_from_totals,
)
from test_preflight import ready_manifest


def policy():
    return {
        "min_ready_workers": 4,
        "max_parallel_workers": 2,
        "per_job_cpu_slots": 2,
        "per_job_memory_gib": 8,
        "per_job_scratch_gib": 8,
        "worker_exact_cpu_cores": 96,
        "allowed_worker_instance_types": ["m8gd.24xlarge", "r8gd.24xlarge"],
        "max_cpu_utilization_pct": 70,
        "max_load1_per_core": 0.75,
        "min_free_memory_gib": 32,
        "min_free_root_gib": 64,
        "min_free_home_gib": 10,
        "min_free_tmp_gib": 10,
        "min_free_shm_pct": 10,
        "require_separate_shm_device": True,
        "require_shm_tmpfs": True,
        "min_free_scratch_gib": 100,
        "min_free_data_gib": 1,
        "warn_data_free_gib_below": 10,
        "require_separate_scratch_device": True,
        "cpu_reserve_cores": 8,
        "cpu_psi_avg10_max": 20,
        "io_psi_avg10_max": 10,
        "io_full_psi_avg10_max": 5,
        "d_state_processes_max": 2,
        "heartbeat_ttl_seconds": 60,
        "max_jobs_per_worker": 1,
        "max_runtime_seconds": 1800,
        "nice": 19,
        "ionice_class": 3,
    }


def snapshot(cores=96, now=1000.0):
    return {
        "captured_at_epoch": now,
        "hostname": "test-worker",
        "cpu_cores": cores,
        "cpu_utilization_pct": 10.0,
        "load1": 6.4,
        "load1_per_core": 0.1,
        "cpu_psi_avg10": 1.0,
        "io_psi_avg10": 1.0,
        "io_full_psi_avg10": 0.1,
        "memory_available_gib": 128.0,
        "root_free_bytes": 496 * (1 << 30),
        "root_total_bytes": 526 * (1 << 30),
        "root_free_gib": 496.0,
        "root_total_gib": 526.0,
        "scratch_free_gib": 512.0,
        "scratch_total_gib": 1024.0,
        "data_free_gib": 128.0,
        "home_free_gib": 512.0,
        "tmp_free_gib": 128.0,
        "shm_free_bytes": 200 * (1 << 30),
        "shm_total_bytes": 249 * (1 << 30),
        "shm_free_gib": 200.0,
        "shm_total_gib": 249.0,
        "shm_free_pct": round(100.0 * 200 / 249, 3),
        "shm_mount_type": "tmpfs",
        "shm_is_tmpfs": True,
        "shm_is_separate_device": True,
        "scratch_is_separate_device": True,
        "d_state_processes": 0,
    }


def ready_inputs(now=1000.0):
    manifest = ready_manifest()
    coordinator = snapshot(cores=192, now=now)
    workers = {
        worker["name"]: snapshot(cores=worker["cpu_cores"], now=now)
        for worker in manifest["workers"]
    }
    return manifest, coordinator, workers


class MountTypeTests(unittest.TestCase):
    def test_exact_mountpoint_uses_topmost_matching_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            mounts = Path(tmp) / "mounts"
            mounts.write_text(
                "disk /dev/shm ext4 rw 0 0\n"
                "tmpfs /dev/shm tmpfs rw,nosuid,nodev 0 0\n"
            )
            self.assertEqual(_mount_type_for(Path("/dev/shm"), mounts), "tmpfs")

    def test_missing_mountpoint_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            mounts = Path(tmp) / "mounts"
            mounts.write_text("tmpfs /run tmpfs rw 0 0\\n")
            with self.assertRaisesRegex(ValueError, "mount entry"):
                _mount_type_for(Path("/dev/shm"), mounts)


class CpuUtilizationTests(unittest.TestCase):
    def test_cpu_utilization_from_proc_stat_deltas(self):
        self.assertAlmostEqual(cpu_utilization_from_totals((1000, 600), (1200, 740)), 30.0)

    def test_non_monotonic_cpu_counters_rejected(self):
        with self.assertRaises(ValueError):
            cpu_utilization_from_totals((100, 50), (100, 50))


class ResourceAssessmentTests(unittest.TestCase):
    def test_healthy_snapshot_is_eligible(self):
        result = assess_snapshot(snapshot(), policy(), expected_cores=96)
        self.assertTrue(result["eligible"])
        self.assertEqual(result["recommended_job_cpu_slots"], 2)
        self.assertGreaterEqual(result["available_cpu_slots"], 2)

    def test_cpu_and_load_pressure_hold_worker(self):
        sample = snapshot()
        sample["cpu_utilization_pct"] = 78.0
        sample["load1_per_core"] = 0.9
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("CPU utilization" in reason for reason in result["reasons"]))
        self.assertTrue(any("load/core" in reason for reason in result["reasons"]))

    def test_low_scratch_or_shared_device_holds_worker(self):
        sample = snapshot()
        sample["scratch_free_gib"] = 104.0
        sample["scratch_is_separate_device"] = False
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("scratch" in reason for reason in result["reasons"]))

    def test_root_capacity_below_floor_is_infeasible_even_when_empty(self):
        sample = snapshot()
        sample["root_total_bytes"] = 30 * (1 << 30)
        sample["root_free_bytes"] = 29 * (1 << 30)
        sample["root_total_gib"] = 30.0
        sample["root_free_gib"] = 29.0
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("root capacity" in reason for reason in result["reasons"]))

    def test_low_root_free_space_holds_worker(self):
        sample = snapshot()
        sample["root_free_bytes"] = 20 * (1 << 30)
        sample["root_free_gib"] = 20.0
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("root free space" in reason for reason in result["reasons"]))

    def test_shared_memory_exhaustion_holds_worker(self):
        sample = snapshot()
        sample["shm_free_bytes"] = 0
        sample["shm_free_gib"] = 0.0
        sample["shm_free_pct"] = 0.0
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("shared-memory free" in reason for reason in result["reasons"]))

    def test_missing_or_inconsistent_shared_memory_receipt_fails_closed(self):
        sample = snapshot()
        del sample["shm_free_bytes"]
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("shm_free_bytes" in reason for reason in result["reasons"]))

        sample = snapshot()
        sample["shm_free_pct"] = 100.0
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("inconsistent" in reason for reason in result["reasons"]))

    def test_missing_root_receipt_fails_closed(self):
        sample = snapshot()
        del sample["root_total_bytes"]
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("root_total_bytes" in reason for reason in result["reasons"]))

    def test_free_byte_counts_cannot_exceed_capacity(self):
        sample = snapshot()
        sample["root_free_bytes"] = sample["root_total_bytes"] + 1
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("root free space exceeds" in reason for reason in result["reasons"]))

        sample = snapshot()
        sample["shm_free_bytes"] = sample["shm_total_bytes"] + 1
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("shared-memory free space exceeds" in reason for reason in result["reasons"]))

    def test_invalid_shared_memory_policy_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "min_free_shm_pct"):
            assess_snapshot(snapshot(), {**policy(), "min_free_shm_pct": 100.1})
        with self.assertRaisesRegex(ValueError, "require_shm_tmpfs"):
            assess_snapshot(snapshot(), {**policy(), "require_shm_tmpfs": "true"})

    def test_non_tmpfs_shared_memory_mount_holds_worker(self):
        sample = snapshot()
        sample["shm_mount_type"] = "ext4"
        sample["shm_is_tmpfs"] = False
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("verified as tmpfs" in reason for reason in result["reasons"]))

    def test_nonseparate_shared_memory_device_holds_worker(self):
        sample = snapshot()
        sample["shm_is_separate_device"] = False
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("shared memory must be on a device" in reason for reason in result["reasons"]))

    def test_snapshot_collector_reports_exact_root_and_shared_memory_capacity(self):
        usage = namedtuple("usage", "total used free")
        gib = 1 << 30
        samples = [
            usage(1024 * gib, 512 * gib, 512 * gib),  # scratch
            usage(512 * gib, 256 * gib, 256 * gib),   # data
            usage(256 * gib, 192 * gib, 64 * gib),    # home
            usage(128 * gib, 0, 128 * gib),           # /tmp
            usage(256 * gib, 128 * gib, 128 * gib),   # root
            usage(64 * gib, 48 * gib, 16 * gib),      # /dev/shm
        ]
        with tempfile.TemporaryDirectory() as tmp:
            scratch = Path(tmp) / "scratch"
            data = Path(tmp) / "data"
            scratch.mkdir()
            data.mkdir()
            with (
                patch("resource_governor._read_cpu_totals", side_effect=[(100, 50), (200, 100)]),
                patch("resource_governor._memory_available_gib", return_value=128.0),
                patch("resource_governor._count_d_state_processes", return_value=0),
                patch("resource_governor._read_avg10", return_value=0.5),
                patch("resource_governor.shutil.disk_usage", side_effect=samples),
                patch("resource_governor.os.cpu_count", return_value=96),
            ):
                result = collect_local_snapshot(
                    scratch, data, sample_interval_s=0.2, sleep=lambda _: None
                )
        self.assertEqual(result["root_free_bytes"], 128 * gib)
        self.assertEqual(result["root_total_bytes"], 256 * gib)
        self.assertEqual(result["home_free_gib"], 64.0)
        self.assertEqual(result["tmp_free_gib"], 128.0)
        self.assertEqual(result["shm_free_bytes"], 16 * gib)
        self.assertEqual(result["shm_total_bytes"], 64 * gib)
        self.assertEqual(result["shm_free_pct"], 25.0)
        self.assertEqual(result["shm_mount_type"], "tmpfs")
        self.assertTrue(result["shm_is_tmpfs"])
        self.assertIsInstance(result["shm_is_separate_device"], bool)

    def test_low_home_space_holds_worker(self):
        sample = snapshot()
        sample["home_free_gib"] = 0.0
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("home free space" in reason for reason in result["reasons"]))

    def test_low_tmp_space_holds_worker(self):
        sample = snapshot()
        sample["tmp_free_gib"] = 0.0
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("temporary-filesystem free space" in reason for reason in result["reasons"]))

    def test_low_data_volume_is_warning_when_scratch_is_separate(self):
        sample = snapshot(cores=96)
        sample["data_free_gib"] = 4.6
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertTrue(result["eligible"])
        self.assertTrue(result["warnings"])

    def test_memory_and_d_state_limits_are_enforced(self):
        sample = snapshot()
        sample["memory_available_gib"] = 20.0
        sample["d_state_processes"] = 3
        result = assess_snapshot(sample, policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("memory" in reason for reason in result["reasons"]))
        self.assertTrue(any("D-state" in reason for reason in result["reasons"]))

    def test_snapshot_cpu_count_must_match_manifest(self):
        result = assess_snapshot(snapshot(cores=64), policy(), expected_cores=96)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("does not match manifest" in reason for reason in result["reasons"]))


class FleetAdviceTests(unittest.TestCase):
    def test_coordinator_shared_memory_exhaustion_holds_fleet(self):
        manifest, coordinator, workers = ready_inputs()
        coordinator["shm_free_bytes"] = 0
        coordinator["shm_free_gib"] = 0.0
        coordinator["shm_free_pct"] = 0.0
        result = build_advice(manifest, coordinator, workers, now_epoch=1000.0)
        self.assertEqual(result["status"], "HOLD")
        self.assertFalse(result["coordinator_assessment"]["eligible"])
        self.assertFalse(result["dispatch_enabled"])
        self.assertEqual(result["selected_workers"], [])

    def test_ready_fleet_is_capped_at_two_and_never_dispatched(self):
        manifest, coordinator, workers = ready_inputs()
        result = build_advice(manifest, coordinator, workers, now_epoch=1000.0)
        self.assertEqual(result["status"], "READY_FOR_SIGNED_LEASE_REVIEW")
        self.assertFalse(result["dispatch_enabled"])
        self.assertEqual(len(result["selected_workers"]), 2)

    def test_missing_identity_or_cross_vpc_route_fails_closed(self):
        manifest, coordinator, workers = ready_inputs()
        manifest["workers"][0]["network_path"]["kind"] = "unverified_cross_vpc"
        result = build_advice(manifest, coordinator, workers, now_epoch=1000.0)
        self.assertEqual(result["status"], "HOLD")
        self.assertEqual(result["selected_workers"], [])
        self.assertFalse(result["dispatch_enabled"])
        self.assertTrue(any("cross-VPC route is unverified" in error for error in result["preflight_errors"]))

    def test_stale_worker_snapshot_fails_closed(self):
        manifest, coordinator, workers = ready_inputs()
        workers["x24-1"]["captured_at_epoch"] = 800.0
        result = build_advice(manifest, coordinator, workers, now_epoch=1000.0)
        self.assertEqual(result["status"], "HOLD")
        self.assertEqual(result["selected_workers"], [])
        self.assertFalse(result["worker_assessments"]["x24-1"]["eligible"])

    def test_nonfinite_or_negative_coordinator_time_fails_closed(self):
        manifest, coordinator, workers = ready_inputs()
        for value in (float("nan"), float("inf"), float("-inf"), -1.0, True):
            with self.subTest(now_epoch=value):
                with self.assertRaisesRegex(ValueError, "finite nonnegative timestamp"):
                    build_advice(manifest, coordinator, workers, now_epoch=value)

    def test_one_overloaded_worker_prevents_fleet_admission(self):
        manifest, coordinator, workers = ready_inputs()
        workers["x24-3"]["cpu_utilization_pct"] = 90.0
        result = build_advice(manifest, coordinator, workers, now_epoch=1000.0)
        self.assertEqual(result["status"], "HOLD")
        self.assertNotIn("x24-3", result["resource_candidates"])
        self.assertEqual(result["selected_workers"], [])


if __name__ == "__main__":
    unittest.main()
