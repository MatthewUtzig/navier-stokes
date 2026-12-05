import unittest

from moana.fleet_identity_guard import (
    AdmissionEvidence,
    Candidate,
    Capability,
    FleetRole,
    InstanceIdentity,
    validate_candidate,
)


def candidate():
    identity = InstanceIdentity(
        instance_id="i-pinned",
        instance_type="x24-pinned-type",
        vpc_id="vpc-pinned",
        subnet_id="subnet-pinned",
        availability_zone="us-east-2b",
        private_ip="10.0.0.10",
    )
    return Candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, identity), identity


def evidence(**overrides):
    values = dict(
        kukulu_worker_admitted=True,
        private_route_verified=True,
        cpu_percent=20.0,
        cpu_sample_age_seconds=1.0,
        memory_available_gib=128.0,
        min_memory_available_gib=16.0,
        scratch_free_gib=200.0,
        min_scratch_free_gib=10.0,
        io_psi_some_avg10=1.0,
        io_psi_full_avg10=0.1,
        max_io_psi_some_avg10=10.0,
        max_io_psi_full_avg10=5.0,
        d_state_processes=0,
        max_d_state_processes=2,
        resource_sample_age_seconds=1.0,
        max_resource_sample_age_seconds=10.0,
    )
    values.update(overrides)
    return AdmissionEvidence(**values)


class ResourceAdmissionPolicyTests(unittest.TestCase):
    def validate(self, value):
        cand, actual = candidate()
        return validate_candidate(cand, actual, Capability.COMPUTE, value)

    def test_complete_fresh_resource_snapshot_is_admitted(self):
        result = self.validate(evidence())
        self.assertTrue(result.eligible, result.reason)

    def test_missing_resource_snapshot_fails_closed(self):
        result = self.validate(
            AdmissionEvidence(
                kukulu_worker_admitted=True,
                private_route_verified=True,
                cpu_percent=20.0,
                cpu_sample_age_seconds=1.0,
            )
        )
        self.assertFalse(result.eligible)
        self.assertIn("telemetry is missing", result.reason)

    def test_low_scratch_space_is_rejected(self):
        result = self.validate(evidence(scratch_free_gib=9.99))
        self.assertFalse(result.eligible)
        self.assertIn("scratch space", result.reason)

    def test_low_available_memory_is_rejected(self):
        result = self.validate(evidence(memory_available_gib=15.99))
        self.assertFalse(result.eligible)
        self.assertIn("available memory", result.reason)

    def test_high_some_io_pressure_is_rejected(self):
        result = self.validate(evidence(io_psi_some_avg10=10.01))
        self.assertFalse(result.eligible)
        self.assertIn("I/O PSI some", result.reason)

    def test_high_full_io_pressure_is_rejected(self):
        result = self.validate(evidence(io_psi_full_avg10=5.01))
        self.assertFalse(result.eligible)
        self.assertIn("I/O PSI full", result.reason)

    def test_d_state_saturation_is_rejected(self):
        result = self.validate(evidence(d_state_processes=3))
        self.assertFalse(result.eligible)
        self.assertIn("D-state", result.reason)

    def test_stale_resource_snapshot_is_rejected(self):
        result = self.validate(evidence(resource_sample_age_seconds=10.01))
        self.assertFalse(result.eligible)
        self.assertIn("stale", result.reason)

    def test_evidence_cannot_relax_minimum_scratch_floor(self):
        result = self.validate(evidence(scratch_free_gib=1.0, min_scratch_free_gib=0.0))
        self.assertFalse(result.eligible)
        self.assertIn("cannot be relaxed", result.reason)

    def test_evidence_cannot_relax_minimum_memory_floor(self):
        result = self.validate(
            evidence(memory_available_gib=1.0, min_memory_available_gib=0.0)
        )
        self.assertFalse(result.eligible)
        self.assertIn("cannot be relaxed", result.reason)

    def test_evidence_cannot_raise_io_pressure_ceilings(self):
        result = self.validate(
            evidence(io_psi_some_avg10=90.0, max_io_psi_some_avg10=100.0)
        )
        self.assertFalse(result.eligible)
        self.assertIn("cannot be relaxed", result.reason)

    def test_evidence_cannot_raise_d_state_ceiling(self):
        result = self.validate(
            evidence(d_state_processes=20, max_d_state_processes=100)
        )
        self.assertFalse(result.eligible)
        self.assertIn("cannot be relaxed", result.reason)

    def test_non_numeric_resource_evidence_fails_closed(self):
        result = self.validate(evidence(io_psi_some_avg10="0.1"))
        self.assertFalse(result.eligible)
        self.assertIn("telemetry is missing or non-finite", result.reason)

    def test_evidence_cannot_raise_resource_age_ceiling(self):
        result = self.validate(
            evidence(resource_sample_age_seconds=20.0, max_resource_sample_age_seconds=100.0)
        )
        self.assertFalse(result.eligible)
        self.assertIn("cannot be relaxed", result.reason)


if __name__ == "__main__":
    unittest.main()
