import json
from pathlib import Path
import unittest
from dataclasses import replace

from moana_resource_governor import (
    GovernorPolicy, GovernorState, recommend_budget,
)


def healthy_metrics():
    return {
        "sample_age_seconds": 2,
        "cpu_count": 96,
        "load1": 12.0,
        "cpu_psi_some_avg10_pct": 0.0,
        "cpu_psi_full_avg10_pct": 0.0,
        "io_psi_some_avg10_pct": 0.0,
        "io_psi_full_avg10_pct": 0.0,
        "memory_available_pct": 60.0,
        "scratch_free_gib": 500.0,
        "shm_free_gib": 64.0,
        "root_disk_used_pct": 40.0,
        "d_state_processes": 0,
        "active_cpu_jobs": 0,
        "active_io_jobs": 0,
    }


class ResourceGovernorTests(unittest.TestCase):
    def test_healthy_worker_gets_bounded_new_task_caps(self):
        result = recommend_budget(healthy_metrics())
        self.assertEqual(result.mode, "normal")
        self.assertEqual(result.max_new_cpu_tasks, 2)
        self.assertEqual(result.max_new_io_tasks, 1)

    def test_active_jobs_reduce_new_admission_caps_without_killing_jobs(self):
        metrics = healthy_metrics()
        metrics.update(active_cpu_jobs=2, active_io_jobs=1)
        result = recommend_budget(metrics)
        self.assertEqual((result.max_new_cpu_tasks, result.max_new_io_tasks), (0, 0))
        self.assertEqual(result.mode, "normal")

    def test_soft_pressure_throttles_new_work(self):
        metrics = healthy_metrics()
        metrics["cpu_psi_some_avg10_pct"] = 12.0
        result = recommend_budget(metrics)
        self.assertEqual(result.mode, "throttled")
        self.assertEqual(result.max_new_cpu_tasks, 1)
        self.assertIn("cpu_pressure", result.reasons)

    def test_hard_pressure_pauses_new_work(self):
        metrics = healthy_metrics()
        metrics["io_psi_full_avg10_pct"] = 2.0
        result = recommend_budget(metrics)
        self.assertEqual(result.mode, "paused")
        self.assertEqual((result.max_new_cpu_tasks, result.max_new_io_tasks), (0, 0))
        self.assertIn("hard_io_stall", result.reasons)

    def test_shared_memory_pressure_throttles_and_pauses_new_work(self):
        metrics = healthy_metrics()
        metrics["shm_free_gib"] = 4.0
        throttled = recommend_budget(metrics)
        self.assertEqual(throttled.mode, "throttled")
        self.assertIn("shared_memory_pressure", throttled.reasons)

        metrics["shm_free_gib"] = 0.0
        paused = recommend_budget(metrics)
        self.assertEqual(paused.mode, "paused")
        self.assertIn("critical_shared_memory_pressure", paused.reasons)
        self.assertEqual((paused.max_new_cpu_tasks, paused.max_new_io_tasks), (0, 0))

    def test_inconsistent_shared_memory_policy_fails_closed(self):
        policy = replace(
            GovernorPolicy(), shm_soft_floor_gib=1.0, shm_hard_floor_gib=2.0
        )
        result = recommend_budget(healthy_metrics(), policy=policy)
        self.assertEqual(result.mode, "paused")
        self.assertIn("inconsistent_shm_thresholds", result.reasons)

    def test_missing_shared_memory_telemetry_fails_closed(self):
        metrics = healthy_metrics()
        del metrics["shm_free_gib"]
        result = recommend_budget(metrics)
        self.assertEqual(result.mode, "paused")
        self.assertIn("missing_or_invalid_metric:shm_free_gib", result.reasons)

    def test_stale_or_malformed_telemetry_fails_closed(self):
        for bad in (None, True, "0.1", float("nan"), float("inf"), -1):
            with self.subTest(bad=bad):
                metrics = healthy_metrics()
                metrics["sample_age_seconds"] = bad
                result = recommend_budget(metrics)
                self.assertEqual(result.mode, "paused")
                self.assertEqual(result.max_new_cpu_tasks, 0)

    def test_out_of_range_psi_and_boolean_cpu_count_fail_closed(self):
        metrics = healthy_metrics()
        metrics["cpu_psi_some_avg10_pct"] = 101
        self.assertEqual(recommend_budget(metrics).mode, "paused")
        metrics = healthy_metrics()
        metrics["cpu_count"] = True
        self.assertEqual(recommend_budget(metrics).mode, "paused")

    def test_load_hysteresis_requires_three_clean_samples_to_resume(self):
        state = GovernorState("paused", 0)
        for expected in ("throttled", "throttled", "normal"):
            result = recommend_budget(healthy_metrics(), prior_state=state)
            self.assertEqual(result.mode, expected)
            state = result.next_state

    def test_soft_pressure_resets_resume_counter(self):
        state = GovernorState("paused", 2)
        metrics = healthy_metrics()
        metrics["memory_available_pct"] = 22
        result = recommend_budget(metrics, prior_state=state)
        self.assertEqual(result.mode, "throttled")
        self.assertEqual(result.next_state.healthy_samples, 0)

    def test_invalid_policy_fails_closed(self):
        policy = replace(GovernorPolicy(), hard_load_per_core=0.1)
        result = recommend_budget(healthy_metrics(), policy=policy)
        self.assertEqual(result.mode, "paused")
        self.assertIn("inconsistent_load_thresholds", result.reasons)

    def test_throttled_budget_cannot_exceed_normal_policy(self):
        for policy in (
            replace(GovernorPolicy(), throttled_cpu_tasks=3),
            replace(GovernorPolicy(), throttled_io_tasks=2),
            replace(GovernorPolicy(), max_cpu_tasks=0),
            replace(GovernorPolicy(), max_io_tasks=0),
        ):
            for pressure in (0.0, 12.0):
                with self.subTest(policy=policy, pressure=pressure):
                    metrics = healthy_metrics()
                    metrics["cpu_psi_some_avg10_pct"] = pressure
                    result = recommend_budget(metrics, policy=policy)
                    self.assertEqual(result.mode, "paused")
                    self.assertEqual((result.max_new_cpu_tasks,
                                      result.max_new_io_tasks), (0, 0))
                    self.assertIn("inconsistent_throttled_task_caps", result.reasons)

    def test_disabled_task_class_stays_disabled_under_pressure(self):
        policy = replace(GovernorPolicy(), max_cpu_tasks=0, throttled_cpu_tasks=0)
        for pressure in (0.0, 12.0):
            metrics = healthy_metrics()
            metrics["cpu_psi_some_avg10_pct"] = pressure
            self.assertEqual(recommend_budget(metrics, policy=policy).max_new_cpu_tasks, 0)

    def test_integer_counter_no_float_rounding(self):
        # Artificial large counter regression, not a deployment policy.
        # Before the fix, 2**53+1 rounded down by one and opened a false slot.
        count = 2**53+1
        policy = replace(GovernorPolicy(), max_cpu_tasks=count)
        metrics = healthy_metrics()
        metrics["active_cpu_jobs"] = count
        self.assertEqual(recommend_budget(metrics, policy=policy).max_new_cpu_tasks, 0)
        metrics["active_cpu_jobs"] = count-1
        self.assertEqual(recommend_budget(metrics, policy=policy).max_new_cpu_tasks, 1)

    def test_invalid_prior_state_fails_closed(self):
        state = GovernorState("paused", -1)
        result = recommend_budget(healthy_metrics(), prior_state=state)
        self.assertEqual(result.mode, "paused")
        self.assertIn("invalid_prior_state", result.reasons)

    def test_example_policy_loads_into_typed_policy(self):
        path = Path(__file__).with_name("moana-resource-governor-policy.example.json")
        data = json.loads(path.read_text())
        policy = GovernorPolicy(**data)
        result = recommend_budget(healthy_metrics(), policy=policy)
        self.assertEqual(result.mode, "normal")
        self.assertEqual(result.max_new_cpu_tasks, 2)


if __name__ == "__main__":
    unittest.main()
