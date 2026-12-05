import importlib.util
import json
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "research" / "moana_x48_hub_four_x24_policy.template.json"
MODULE_PATH = ROOT / "tools" / "moana_x24_fleet" / "validate_enrollment_receipt_v93.py"
SPEC = importlib.util.spec_from_file_location("moana_enrollment_v93_template_test", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)
AdmissionPolicy = MODULE.AdmissionPolicy


class X48FourX24TemplateTests(unittest.TestCase):
    def test_x48_is_coordinator_and_exact_four_x24_are_workers(self):
        policy = json.loads(TEMPLATE.read_text())
        self.assertEqual(policy["schema"], "moana.federation.policy.v2")
        self.assertEqual(policy["coordinator_id"], "x48")
        self.assertEqual(set(policy["workers"]), {
            "x24-01", "x24-02", "x24-03", "x24-04"
        })
        self.assertNotIn("x48", policy["workers"])

    def test_all_worker_placeholders_remain_disabled(self):
        policy = json.loads(TEMPLATE.read_text())
        workers = policy["workers"]
        self.assertTrue(all(worker["enabled"] is False for worker in workers.values()))
        machine_ids = [worker["machine_id"] for worker in workers.values()]
        self.assertEqual(len(machine_ids), len(set(machine_ids)))
        self.assertTrue(all(
            len(value) == 32 and all(c in "0123456789abcdef" for c in value)
            for value in machine_ids
        ))

    def test_strict_admission_and_capacity_caps(self):
        policy = json.loads(TEMPLATE.read_text())
        admission = policy["admission"]
        self.assertEqual(admission["min_scratch_free_gib"], 128)
        self.assertEqual(admission["min_available_memory_gib"], 32)
        self.assertEqual(admission["max_load_per_cpu"], 0.5)
        self.assertEqual(admission["max_cpu_psi"], 5.0)
        self.assertEqual(admission["max_io_psi"], 5.0)
        self.assertEqual(admission["max_root_used_percent"], 85.0)
        self.assertEqual(admission["max_telemetry_age_seconds"], 15)
        self.assertEqual(policy["per_job_limits"]["cpu_slots"], 1)
        self.assertEqual(policy["per_job_limits"]["memory_gib"], 4)
        self.assertEqual(policy["capacity"]["global_active_job_cap"], 2)
        self.assertEqual(policy["capacity"]["per_worker_active_job_cap"], 1)

    def test_admission_factory_matches_template_thresholds(self):
        admission = json.loads(TEMPLATE.read_text())["admission"]
        policy = AdmissionPolicy.x48_four_x24(("https://moana.internal",))
        self.assertEqual(policy.min_scratch_free_bytes, admission["min_scratch_free_gib"] * 1024**3)
        self.assertEqual(policy.min_available_memory_bytes, admission["min_available_memory_gib"] * 1024**3)
        self.assertEqual(policy.max_load_per_cpu, admission["max_load_per_cpu"])
        self.assertEqual(policy.max_cpu_psi_some_avg10, admission["max_cpu_psi"])
        self.assertEqual(policy.max_io_psi_some_avg10, admission["max_io_psi"])
        self.assertEqual(policy.max_io_psi_full_avg10, admission["max_io_psi"])
        self.assertEqual(policy.max_root_used_percent, admission["max_root_used_percent"])
        self.assertEqual(policy.max_telemetry_age_seconds, admission["max_telemetry_age_seconds"])

    def test_runtime_patch_and_negative_test_pin_telemetry_age(self):
        patch = (ROOT / "research" / "MOANA_X48_HUB_FOUR_X24_STRICT_ADMISSION.patch").read_text()
        runtime_test = (ROOT / "research" / "test_moana_x48_hub_four_x24_policy.py").read_text()
        self.assertIn('"max_telemetry_age_seconds": 15.0', patch)
        self.assertIn('("max_telemetry_age_seconds", lambda p: p["admission"].__setitem__("max_telemetry_age_seconds", 60.0))', runtime_test)


if __name__ == "__main__":
    unittest.main()
