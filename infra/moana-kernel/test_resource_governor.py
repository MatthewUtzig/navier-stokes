import unittest

from resource_governor import assess_snapshot, build_advice, cpu_utilization_from_totals
from test_preflight import ready_manifest


def policy():
    return {
        "min_ready_workers": 4,
        "max_parallel_workers": 2,
        "per_job_cpu_slots": 2,
        "per_job_memory_gib": 8,
        "per_job_scratch_gib": 8,
        "worker_min_cpu_cores": 64,
        "max_cpu_utilization_pct": 70,
        "max_load1_per_core": 0.75,
        "min_free_memory_gib": 32,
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


def snapshot(cores=64, now=1000.0):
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
        "scratch_free_gib": 512.0,
        "scratch_total_gib": 1024.0,
        "data_free_gib": 128.0,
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


class CpuUtilizationTests(unittest.TestCase):
    def test_cpu_utilization_from_proc_stat_deltas(self):
        self.assertAlmostEqual(cpu_utilization_from_totals((1000, 600), (1200, 740)), 30.0)

    def test_non_monotonic_cpu_counters_rejected(self):
        with self.assertRaises(ValueError):
            cpu_utilization_from_totals((100, 50), (100, 50))


class ResourceAssessmentTests(unittest.TestCase):
    def test_healthy_snapshot_is_eligible(self):
        result = assess_snapshot(snapshot(), policy(), expected_cores=64)
        self.assertTrue(result["eligible"])
        self.assertEqual(result["recommended_job_cpu_slots"], 2)
        self.assertGreaterEqual(result["available_cpu_slots"], 2)

    def test_cpu_and_load_pressure_hold_worker(self):
        sample = snapshot()
        sample["cpu_utilization_pct"] = 78.0
        sample["load1_per_core"] = 0.9
        result = assess_snapshot(sample, policy(), expected_cores=64)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("CPU utilization" in reason for reason in result["reasons"]))
        self.assertTrue(any("load/core" in reason for reason in result["reasons"]))

    def test_low_scratch_or_shared_device_holds_worker(self):
        sample = snapshot()
        sample["scratch_free_gib"] = 104.0
        sample["scratch_is_separate_device"] = False
        result = assess_snapshot(sample, policy(), expected_cores=64)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("scratch" in reason for reason in result["reasons"]))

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
        result = assess_snapshot(sample, policy(), expected_cores=64)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("memory" in reason for reason in result["reasons"]))
        self.assertTrue(any("D-state" in reason for reason in result["reasons"]))

    def test_snapshot_cpu_count_must_match_manifest(self):
        result = assess_snapshot(snapshot(cores=96), policy(), expected_cores=64)
        self.assertFalse(result["eligible"])
        self.assertTrue(any("does not match manifest" in reason for reason in result["reasons"]))


class FleetAdviceTests(unittest.TestCase):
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
