#!/usr/bin/env python3
"""Regression tests for fail-closed Moana admission validation."""
from __future__ import annotations

import copy
import json
import tempfile
import unittest
from pathlib import Path

from validate_queue import REQUIRED_GATES, load_json, validate


ROOT = Path(__file__).resolve().parent


class AdmissionValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.topology = load_json(ROOT / "topology.json")
        cls.queue = load_json(ROOT / "tasks" / "queue.json")

    def test_live_snapshot_is_valid_proposal_but_not_dispatchable(self):
        errors = validate(self.topology, self.queue)
        self.assertEqual(errors, [])
        self.assertFalse(self.topology["dispatch_enabled"])
        self.assertEqual(
            sum(w["eligible"] for p in self.topology["pools"] for w in p["workers"]),
            0,
        )

    def test_dispatch_cannot_be_enabled_with_unadmitted_workers(self):
        topology = copy.deepcopy(self.topology)
        topology["dispatch_enabled"] = True
        self.assertTrue(any("workers are not admitted" in e for e in validate(topology, self.queue)))

    def test_each_gate_is_required_for_eligibility(self):
        topology = copy.deepcopy(self.topology)
        worker = topology["pools"][0]["workers"][0]
        worker["host_binding_verified"] = True
        worker["admission_gates"] = {gate: True for gate in REQUIRED_GATES}
        worker["admission_gates"]["private_vpc_path_verified"] = False
        worker["eligible"] = True
        self.assertTrue(any("eligible flag" in e for e in validate(topology, self.queue)))

    def test_pool_coordinator_must_be_admitted_when_dispatch_enabled(self):
        topology = copy.deepcopy(self.topology)
        topology["dispatch_enabled"] = True
        topology["hub"]["coordinator_service_active"] = True
        topology["hub"]["moana_config_present"] = True
        for pool in topology["pools"]:
            for worker in pool["workers"]:
                worker["host_binding_verified"] = True
                worker["admission_gates"] = {gate: True for gate in REQUIRED_GATES}
                worker["eligible"] = True
        topology["pools"][0]["workers"][0]["eligible"] = False
        errors = validate(topology, self.queue)
        self.assertTrue(any("coordinator x24-123 is not admitted" in e for e in errors))

    def test_running_task_is_rejected_while_dispatch_disabled(self):
        queue = copy.deepcopy(self.queue)
        queue["tasks"][0]["status"] = "running"
        self.assertTrue(any("running task forbidden" in e for e in validate(self.topology, queue)))

    def test_unknown_worker_is_rejected(self):
        queue = copy.deepcopy(self.queue)
        queue["tasks"][0]["preferred_worker"] = "x24-not-in-roster"
        self.assertTrue(any("unknown worker" in e for e in validate(self.topology, queue)))

    def test_malformed_or_missing_json_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / "missing.json"
            with self.assertRaises(ValueError):
                load_json(missing)
            malformed = Path(directory) / "bad.json"
            malformed.write_text("{")
            with self.assertRaises(ValueError):
                load_json(malformed)


if __name__ == "__main__":
    unittest.main(verbosity=2)
