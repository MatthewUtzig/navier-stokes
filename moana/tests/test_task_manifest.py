import copy
import json
import unittest
from pathlib import Path

from moana.task_manifest import validate_task_manifest, require_valid_task_manifest


MANIFEST = Path(__file__).resolve().parents[2] / "docs" / "MOANA_Q5_ENDPOINT_REPLAY_DAG_20261205.json"


class TaskManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.valid = json.loads(MANIFEST.read_text(encoding="utf-8"))

    def mutated(self, change):
        value = copy.deepcopy(self.valid)
        change(value)
        return value

    def test_committed_q5_plan_is_valid_but_plan_only(self):
        self.assertEqual(validate_task_manifest(self.valid), ())
        self.assertEqual(require_valid_task_manifest(self.valid)["dispatch_state"], "HOLD")

    def test_dispatch_cannot_be_enabled_by_manifest_edit(self):
        value = self.mutated(lambda m: m.update(dispatch_state="READY"))
        self.assertIn("dispatch_state must remain HOLD", validate_task_manifest(value))

    def test_observer_role_cannot_be_promoted(self):
        value = self.mutated(lambda m: m["logical_roles"]["x24-02"].update(capability="conditional_compute"))
        self.assertTrue(any("x24-02" in e for e in validate_task_manifest(value)))

    def test_compute_budget_cannot_exceed_one_slot(self):
        value = self.mutated(lambda m: m["tasks"][0]["budget"].update(cpu_slots=2))
        self.assertTrue(any("one-slot" in e for e in validate_task_manifest(value)))

    def test_observer_task_cannot_receive_compute_budget(self):
        value = self.mutated(lambda m: m["tasks"][1].update(budget={"cpu_slots": 1}))
        self.assertTrue(any("non-compute task" in e for e in validate_task_manifest(value)))

    def test_exact_replay_depends_on_control_plane_witness(self):
        value = self.mutated(lambda m: m["tasks"][0].update(depends_on=[]))
        self.assertTrue(any("dependency list" in e for e in validate_task_manifest(value)))

    def test_dependency_cycle_is_rejected(self):
        value = self.mutated(lambda m: m["tasks"][0].update(depends_on=["Q5-05"]))
        errors = validate_task_manifest(value)
        self.assertTrue(any("cycle" in e for e in errors))

    def test_cross_vpc_or_public_fallback_is_rejected(self):
        value = self.mutated(lambda m: m["sync_policy"].update(public_fallback=True))
        self.assertTrue(any("public_fallback" in e for e in validate_task_manifest(value)))

    def test_unknown_or_missing_task_is_rejected(self):
        value = self.mutated(lambda m: m["tasks"].pop())
        self.assertTrue(any("task ids" in e for e in validate_task_manifest(value)))

    def test_coefficient_and_source_commit_are_pinned(self):
        value = self.mutated(lambda m: m.update(source_coefficient=1397953700))
        self.assertTrue(any("source_coefficient" in e for e in validate_task_manifest(value)))
        value = self.mutated(lambda m: m.update(source_commit="not-a-commit"))
        self.assertTrue(any("source_commit" in e for e in validate_task_manifest(value)))

    def test_blowup_claim_is_not_permitted(self):
        value = self.mutated(lambda m: m.update(blowup_established=True))
        self.assertIn("manifest must not claim blow-up", validate_task_manifest(value))

    def test_float_source_coefficient_is_rejected(self):
        value = self.mutated(lambda m: m.update(source_coefficient=float(1397689981)))
        self.assertTrue(any("source_coefficient" in e for e in validate_task_manifest(value)))

    def test_boolean_and_float_compute_budgets_are_rejected(self):
        value = self.mutated(lambda m: m["tasks"][0]["budget"].update(cpu_slots=True))
        self.assertTrue(any("integer one-slot" in e for e in validate_task_manifest(value)))
        value = self.mutated(lambda m: m["tasks"][0]["budget"].update(cpu_slots=1.0))
        self.assertTrue(any("integer one-slot" in e for e in validate_task_manifest(value)))

    def test_float_resource_policy_is_rejected(self):
        value = self.mutated(lambda m: m["resource_policy"].update(max_cpu_utilization_percent=70.0))
        self.assertTrue(any("max_cpu_utilization_percent" in e for e in validate_task_manifest(value)))

    def test_unhashable_dependency_is_rejected_without_exception(self):
        value = self.mutated(lambda m: m["tasks"][0].update(depends_on=[["Q5-04"]]))
        errors = validate_task_manifest(value)
        self.assertTrue(any("dependency names must be strings" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
