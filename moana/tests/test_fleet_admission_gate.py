import unittest

from moana.fleet_admission_gate import FleetAdmissionGate
from moana.fleet_identity_guard import (
    AdmissionEvidence,
    Candidate,
    Capability,
    FleetRole,
    InstanceIdentity,
)


def identity(
    instance_id: str,
    instance_type: str = "test-x24-type",
    vpc_id: str = "vpc-test",
) -> InstanceIdentity:
    return InstanceIdentity(
        instance_id=instance_id,
        instance_type=instance_type,
        vpc_id=vpc_id,
        subnet_id="subnet-test",
        availability_zone="us-east-2b",
        private_ip=f"10.0.0.{int(instance_id[-1], 16) + 1}",
    )


def roster(worker_vpc_id="vpc-test"):
    return [
        Candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, identity("i-1", vpc_id=worker_vpc_id)),
        Candidate("x24-02", FleetRole.OBSERVER_ONLY, identity("i-2", vpc_id=worker_vpc_id)),
        Candidate("x24-i8g", FleetRole.REPOSITORY_OBSERVATION, identity("i-3", vpc_id=worker_vpc_id)),
        Candidate("x24-original", FleetRole.CONTROL_PLANE_WITNESS, identity("i-4", vpc_id=worker_vpc_id)),
    ]


def make_gate(
    actuals=None,
    evidence=None,
    identity_error=None,
    coordinator_actual=None,
    coordinator_expected=None,
    coordinator_error=False,
    include_coordinator=True,
    candidates=None,
):
    actuals = actuals or {
        "x24-01": identity("i-1"),
        "x24-02": identity("i-2"),
        "x24-i8g": identity("i-3"),
        "x24-original": identity("i-4"),
    }
    evidence = evidence or {
        "x24-01": AdmissionEvidence(
            kukulu_worker_admitted=True,
            private_route_verified=True,
            cpu_percent=35.0,
            cpu_sample_age_seconds=1.0,
            memory_available_gib=128.0,
            scratch_free_gib=200.0,
            io_psi_some_avg10=0.1,
            io_psi_full_avg10=0.0,
            d_state_processes=0,
            resource_sample_age_seconds=1.0,
            serial_build_coordinator_ready=True,
        ),
        "x24-02": AdmissionEvidence(),
        "x24-i8g": AdmissionEvidence(private_route_verified=True),
        "x24-original": AdmissionEvidence(private_route_verified=True),
    }

    def identity_provider(name):
        if identity_error and name == identity_error:
            raise RuntimeError("metadata unavailable")
        return actuals.get(name)

    def evidence_provider(name):
        return evidence.get(name)

    coordinator_actual = coordinator_actual or identity("i-0", "m8gd.48xlarge")
    coordinator_expected = coordinator_expected or identity("i-0", "m8gd.48xlarge")

    def coordinator_identity_provider():
        if coordinator_error:
            raise RuntimeError("coordinator metadata unavailable")
        return coordinator_actual

    coordinator_kwargs = {}
    if include_coordinator:
        coordinator_kwargs = {
            "coordinator_identity_provider": coordinator_identity_provider,
            "coordinator_expected_identity": coordinator_expected,
        }
    return FleetAdmissionGate(
        candidates or roster(),
        identity_provider,
        evidence_provider,
        **coordinator_kwargs,
    )


class FleetAdmissionGateTests(unittest.TestCase):
    def test_full_runtime_roster_must_be_verified(self):
        gate = make_gate()
        result = gate.validate_runtime_roster()
        self.assertTrue(result.eligible, result.reasons)

    def test_offline_fourth_worker_blocks_all_dispatch(self):
        actuals = {
            "x24-01": identity("i-1"),
            "x24-02": identity("i-2"),
            "x24-i8g": None,
            "x24-original": identity("i-4"),
        }
        gate = make_gate(actuals=actuals)
        result = gate.authorize("x24-01", Capability.COMPUTE)
        self.assertFalse(result.eligible)
        self.assertIn("x24-i8g", result.reason)

    def test_identity_mismatch_on_any_roster_member_blocks_dispatch(self):
        actuals = {
            "x24-01": identity("i-1"),
            "x24-02": identity("i-2", "i4g.16xlarge"),
            "x24-i8g": identity("i-3"),
            "x24-original": identity("i-4"),
        }
        gate = make_gate(actuals=actuals)
        result = gate.authorize("x24-01", Capability.COMPUTE)
        self.assertFalse(result.eligible)
        self.assertIn("x24-02", result.reason)

    def test_dispatch_callback_is_not_called_when_admission_fails(self):
        evidence = {
            "x24-01": AdmissionEvidence(
                private_route_verified=True,
                cpu_percent=35.0,
                cpu_sample_age_seconds=1.0,
            ),
            "x24-02": AdmissionEvidence(),
            "x24-i8g": AdmissionEvidence(private_route_verified=True),
            "x24-original": AdmissionEvidence(private_route_verified=True),
        }
        gate = make_gate(evidence=evidence)
        called = []
        with self.assertRaises(PermissionError):
            gate.dispatch(
                lambda value: called.append(value),
                pinned_name="x24-01",
                capability=Capability.COMPUTE,
                args=("must-not-run",),
            )
        self.assertEqual(called, [])

    def test_dispatch_callback_runs_only_after_all_gates_pass(self):
        gate = make_gate()
        called = []
        result = gate.dispatch(
            lambda value, *, marker: called.append((value, marker)) or "ok",
            pinned_name="x24-01",
            capability=Capability.BUILD,
            args=("build-task",),
            kwargs={"marker": "admitted"},
        )
        self.assertEqual(result, "ok")
        self.assertEqual(called, [("build-task", "admitted")])

    def test_invalid_provider_types_fail_closed(self):
        actuals = {
            "x24-01": identity("i-1"),
            "x24-02": identity("i-2"),
            "x24-i8g": identity("i-3"),
            "x24-original": {},
        }
        identity_gate = make_gate(actuals=actuals)
        identity_result = identity_gate.authorize("x24-01", Capability.COMPUTE)
        self.assertFalse(identity_result.eligible)
        self.assertIn("invalid type", identity_result.reason)

        evidence = {
            "x24-01": {},
            "x24-02": AdmissionEvidence(),
            "x24-i8g": AdmissionEvidence(private_route_verified=True),
            "x24-original": AdmissionEvidence(private_route_verified=True),
        }
        evidence_gate = make_gate(evidence=evidence)
        evidence_result = evidence_gate.authorize("x24-01", Capability.COMPUTE)
        self.assertFalse(evidence_result.eligible)
        self.assertIn("missing or invalid", evidence_result.reason)

    def test_provider_failure_fails_closed(self):
        gate = make_gate(identity_error="x24-original")
        result = gate.authorize("x24-01", Capability.COMPUTE)
        self.assertFalse(result.eligible)
        self.assertIn("provider failed", result.reason)

    def test_plain_string_build_capability_never_invokes_dispatcher(self):
        gate = make_gate()
        called = []
        with self.assertRaises(PermissionError):
            gate.dispatch(
                lambda: called.append("dispatched"),
                pinned_name="x24-01",
                capability="build",
            )
        self.assertEqual(called, [])

    def test_observer_role_cannot_be_promoted_by_dispatch_request(self):
        gate = make_gate()
        result = gate.authorize("x24-02", Capability.COMPUTE)
        self.assertFalse(result.eligible)
        self.assertIn("not authorized", result.reason)


    def test_non_observe_access_requires_pinned_coordinator_identity(self):
        gate = make_gate(include_coordinator=False)
        observe = gate.authorize("x24-01", Capability.OBSERVE)
        repository_read = gate.authorize("x24-i8g", Capability.REPOSITORY_READ)
        self.assertTrue(observe.eligible, observe.reason)
        self.assertFalse(repository_read.eligible)
        self.assertIn("coordinator identity", repository_read.reason)

    def test_cross_vpc_worker_is_rejected_even_when_private_route_boolean_is_true(self):
        candidates = roster()
        candidates[0] = Candidate(
            "x24-01",
            FleetRole.CONDITIONAL_COMPUTE,
            identity("i-1", vpc_id="vpc-worker"),
        )
        actuals = {
            "x24-01": identity("i-1", vpc_id="vpc-worker"),
            "x24-02": identity("i-2"),
            "x24-i8g": identity("i-3"),
            "x24-original": identity("i-4"),
        }
        gate = make_gate(candidates=candidates, actuals=actuals)
        result = gate.authorize("x24-01", Capability.COMPUTE)
        self.assertFalse(result.eligible)
        self.assertIn("worker VPC does not match", result.reason)

    def test_coordinator_runtime_identity_must_match_pinned_manifest(self):
        gate = make_gate(
            coordinator_expected=identity("i-0", "m8gd.48xlarge"),
            coordinator_actual=identity("i-9", "m8gd.48xlarge"),
        )
        result = gate.authorize("x24-i8g", Capability.REPOSITORY_READ)
        self.assertFalse(result.eligible)
        self.assertIn("coordinator runtime identity mismatch", result.reason)

    def test_non_observe_access_requires_coordinator_identity_provider(self):
        actuals = {
            "x24-01": identity("i-1"),
            "x24-02": identity("i-2"),
            "x24-i8g": identity("i-3"),
            "x24-original": identity("i-4"),
        }
        evidence = {
            "x24-01": AdmissionEvidence(private_route_verified=True),
            "x24-02": AdmissionEvidence(),
            "x24-i8g": AdmissionEvidence(private_route_verified=True),
            "x24-original": AdmissionEvidence(private_route_verified=True),
        }
        gate = FleetAdmissionGate(
            roster(),
            lambda name: actuals.get(name),
            lambda name: evidence.get(name),
            coordinator_expected_identity=identity("i-0", "m8gd.48xlarge"),
        )
        result = gate.authorize("x24-i8g", Capability.REPOSITORY_READ)
        self.assertFalse(result.eligible)
        self.assertIn("coordinator identity provider is missing", result.reason)

    def test_same_vpc_does_not_replace_private_route_evidence(self):
        evidence = {
            "x24-01": AdmissionEvidence(
                kukulu_worker_admitted=True,
                private_route_verified=False,
                cpu_percent=35.0,
                cpu_sample_age_seconds=1.0,
                memory_available_gib=128.0,
                scratch_free_gib=200.0,
                io_psi_some_avg10=0.1,
                io_psi_full_avg10=0.0,
                d_state_processes=0,
                resource_sample_age_seconds=1.0,
            ),
            "x24-02": AdmissionEvidence(),
            "x24-i8g": AdmissionEvidence(private_route_verified=True),
            "x24-original": AdmissionEvidence(private_route_verified=True),
        }
        gate = make_gate(evidence=evidence)
        result = gate.authorize("x24-01", Capability.COMPUTE)
        self.assertFalse(result.eligible)
        self.assertIn("private VPC route", result.reason)

    def test_coordinator_provider_failure_blocks_dispatch_callback(self):
        gate = make_gate(coordinator_error=True)
        called = []
        with self.assertRaises(PermissionError):
            gate.dispatch(
                lambda: called.append("dispatched"),
                pinned_name="x24-01",
                capability=Capability.COMPUTE,
            )
        self.assertEqual(called, [])

    def test_coordinator_identity_cannot_collide_with_worker_roster(self):
        shared_identity = identity("i-1", "m8gd.48xlarge")
        gate = make_gate(
            coordinator_expected=shared_identity,
            coordinator_actual=shared_identity,
        )
        result = gate.authorize("x24-01", Capability.COMPUTE)
        self.assertFalse(result.eligible)
        self.assertIn("collides with a pinned X24 worker", result.reason)

    def test_incomplete_coordinator_manifest_fails_closed(self):
        incomplete = InstanceIdentity(
            instance_id="i-hub",
            instance_type="m8gd.48xlarge",
            vpc_id=None,
            subnet_id="subnet-hub",
            availability_zone="us-east-2a",
            private_ip="10.0.1.1",
        )
        gate = make_gate(coordinator_expected=incomplete)
        result = gate.authorize("x24-i8g", Capability.REPOSITORY_READ)
        self.assertFalse(result.eligible)
        self.assertIn("identity incomplete", result.reason)


if __name__ == "__main__":
    unittest.main()
