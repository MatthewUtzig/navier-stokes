import json
import unittest
from pathlib import Path

from moana_admission import evaluate_worker, plan_dispatch


POLICY_PATH = Path(__file__).with_name("moana-kernel-policy.example.json")
POLICY = json.loads(POLICY_PATH.read_text())


def ready_worker(worker_id="w1", load=0.25):
    return {
        "worker_id": worker_id,
        "registered": True,
        "private_application_handshake": True,
        "transfer_cost_path_verified": True,
        "same_availability_zone": True,
        "public_route_used": False,
        "load1_per_vcpu": load,
        "available_memory_gib": 64,
        "cpu_psi_some_avg10_percent": 1.0,
        "active_jobs": 0,
        "cpu_slots_available": 1,
        "plugin_abi_compatible": True,
        "kernel_sha256_verified": True,
    }


class MoanaAdmissionTests(unittest.TestCase):
    def policy_enabled(self):
        policy = json.loads(json.dumps(POLICY))
        policy["deployment_state"]["dispatch_enabled"] = True
        policy["deployment_state"]["operator_approval"] = True
        return policy

    def test_ready_worker_is_admitted(self):
        decision = evaluate_worker(ready_worker(), self.policy_enabled())
        self.assertTrue(decision["admitted"], decision["blockers"])

    def test_current_unregistered_worker_fails_closed(self):
        worker = ready_worker()
        worker.update({
            "registered": False,
            "private_application_handshake": False,
            "transfer_cost_path_verified": False,
        })
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("worker_not_authenticated_registered", decision["blockers"])
        self.assertIn("private_application_handshake_not_verified", decision["blockers"])
        self.assertIn("transfer_cost_path_not_verified", decision["blockers"])

    def test_load_memory_and_psi_limits_are_enforced(self):
        worker = ready_worker(load=0.9)
        worker["available_memory_gib"] = 4
        worker["cpu_psi_some_avg10_percent"] = 15
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("load_average_per_vcpu_over_limit", decision["blockers"])
        self.assertIn("available_memory_below_minimum", decision["blockers"])
        self.assertIn("cpu_pressure_over_limit", decision["blockers"])

    def test_missing_telemetry_fails_closed(self):
        worker = ready_worker()
        for key in ("load1_per_vcpu", "available_memory_gib", "cpu_psi_some_avg10_percent"):
            worker.pop(key)
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("load_average_telemetry_missing", decision["blockers"])
        self.assertIn("available_memory_telemetry_missing", decision["blockers"])
        self.assertIn("cpu_pressure_telemetry_missing", decision["blockers"])

    def test_public_route_is_rejected(self):
        worker = ready_worker()
        worker["public_route_used"] = True
        decision = evaluate_worker(worker, self.policy_enabled())
        self.assertFalse(decision["admitted"])
        self.assertIn("public_route_not_excluded", decision["blockers"])

    def test_dispatch_disabled_returns_no_assignments(self):
        workers = [ready_worker("w1"), ready_worker("w2")]
        plan = plan_dispatch(workers, POLICY)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "dispatch_disabled")

    def test_initial_parallel_cap_is_respected(self):
        policy = self.policy_enabled()
        workers = [ready_worker(f"w{i}", load=i / 10) for i in range(1, 5)]
        plan = plan_dispatch(workers, policy)
        self.assertEqual(plan["assignments"], ["w1", "w2"])
        self.assertEqual(plan["parallel_cap"], 2)

    def test_running_jobs_reduce_available_slots(self):
        policy = self.policy_enabled()
        workers = [ready_worker(f"w{i}", load=i / 10) for i in range(1, 5)]
        plan = plan_dispatch(workers, policy, current_running_jobs=1)
        self.assertEqual(plan["assignments"], ["w1"])

    def test_four_worker_scale_up_requires_explicit_policy_change(self):
        policy = self.policy_enabled()
        policy["control_plane"]["max_parallel_workers_active"] = 4
        workers = [ready_worker(f"w{i}", load=i / 10) for i in range(1, 5)]
        plan = plan_dispatch(workers, policy)
        self.assertEqual(plan["assignments"], ["w1", "w2", "w3", "w4"])
        self.assertEqual(plan["parallel_cap"], 4)

    def test_dispatch_requires_operator_approval(self):
        policy = json.loads(json.dumps(POLICY))
        policy["deployment_state"]["dispatch_enabled"] = True
        policy["deployment_state"]["operator_approval"] = False
        plan = plan_dispatch([ready_worker()], policy)
        self.assertEqual(plan["assignments"], [])
        self.assertEqual(plan["reason"], "operator_approval_required")


if __name__ == "__main__":
    unittest.main()
