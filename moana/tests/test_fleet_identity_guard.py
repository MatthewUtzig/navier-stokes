import unittest

from moana.fleet_identity_guard import (
    AdmissionEvidence,
    Candidate,
    Capability,
    FleetRole,
    InstanceIdentity,
    validate_candidate,
    validate_roster,
)


def identity(instance_id: str, instance_type: str = "test-x24-type") -> InstanceIdentity:
    return InstanceIdentity(
        instance_id=instance_id,
        instance_type=instance_type,
        vpc_id="vpc-test",
        subnet_id="subnet-test",
        availability_zone="us-east-2b",
        private_ip=f"10.0.0.{int(instance_id[-1], 16) + 1}",
    )


def candidate(name: str, role: FleetRole, instance_id: str) -> Candidate:
    return Candidate(name, role, identity(instance_id))


def complete_roster():
    return [
        candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1"),
        candidate("x24-02", FleetRole.OBSERVER_ONLY, "i-2"),
        candidate("x24-i8g", FleetRole.REPOSITORY_OBSERVATION, "i-3"),
        candidate("x24-original", FleetRole.CONTROL_PLANE_WITNESS, "i-4"),
    ]


class FleetIdentityGuardTests(unittest.TestCase):
    def test_exact_pinned_roster_is_accepted(self):
        result = validate_roster(complete_roster())
        self.assertTrue(result.eligible, result.reasons)

    def test_missing_or_extra_roster_slot_fails_closed(self):
        roster = complete_roster()[:-1]
        roster.append(Candidate("lanai2", FleetRole.CONDITIONAL_COMPUTE, identity("i-9")))
        result = validate_roster(roster)
        self.assertFalse(result.eligible)
        self.assertTrue(any("missing pinned roles" in reason for reason in result.reasons))
        self.assertTrue(any("non-roster nodes" in reason for reason in result.reasons))

    def test_duplicate_instance_id_is_rejected(self):
        roster = complete_roster()
        roster[1] = candidate("x24-02", FleetRole.OBSERVER_ONLY, "i-1")
        result = validate_roster(roster)
        self.assertFalse(result.eligible)
        self.assertTrue(any("duplicate expected EC2" in reason for reason in result.reasons))

    def test_i4g_staging_host_cannot_impersonate_pinned_x24(self):
        cand = candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1")
        actual = identity("i-1", instance_type="i4g.16xlarge")
        result = validate_candidate(cand, actual, Capability.OBSERVE)
        self.assertFalse(result.eligible)
        self.assertIn("instance_type", result.reason)

    def test_offline_worker_fails_closed(self):
        cand = candidate("x24-i8g", FleetRole.REPOSITORY_OBSERVATION, "i-3")
        result = validate_candidate(cand, None, Capability.REPOSITORY_READ)
        self.assertFalse(result.eligible)
        self.assertIn("offline", result.reason)

    def test_observer_only_cannot_compute(self):
        cand = candidate("x24-02", FleetRole.OBSERVER_ONLY, "i-2")
        result = validate_candidate(
            cand,
            identity("i-2"),
            Capability.COMPUTE,
            AdmissionEvidence(
                kukulu_worker_admitted=True,
                private_route_verified=True,
                cpu_percent=10.0,
            ),
        )
        self.assertFalse(result.eligible)
        self.assertIn("not authorized", result.reason)

    def test_repository_observer_can_read_but_not_compute(self):
        cand = candidate("x24-i8g", FleetRole.REPOSITORY_OBSERVATION, "i-3")
        read_result = validate_candidate(
            cand, identity("i-3"), Capability.REPOSITORY_READ,
            AdmissionEvidence(private_route_verified=True),
        )
        compute_result = validate_candidate(
            cand, identity("i-3"), Capability.COMPUTE,
            AdmissionEvidence(
                kukulu_worker_admitted=True,
                private_route_verified=True,
                cpu_percent=10.0,
            ),
        )
        self.assertTrue(read_result.eligible, read_result.reason)
        self.assertFalse(compute_result.eligible)

    def test_conditional_compute_requires_kukulu_admission(self):
        cand = candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1")
        result = validate_candidate(
            cand, identity("i-1"), Capability.COMPUTE,
            AdmissionEvidence(private_route_verified=True, cpu_percent=10.0),
        )
        self.assertFalse(result.eligible)
        self.assertIn("Kūkülü", result.reason)

    def test_compute_requires_verified_route_and_cpu_headroom(self):
        cand = candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1")
        admitted = AdmissionEvidence(
            kukulu_worker_admitted=True,
            private_route_verified=False,
            cpu_percent=20.0,
        )
        self.assertFalse(
            validate_candidate(cand, identity("i-1"), Capability.COMPUTE, admitted).eligible
        )
        overloaded = AdmissionEvidence(
            kukulu_worker_admitted=True,
            private_route_verified=True,
            cpu_percent=75.0,
            max_cpu_percent=70.0,
        )
        self.assertFalse(
            validate_candidate(cand, identity("i-1"), Capability.COMPUTE, overloaded).eligible
        )

    def test_compute_is_allowed_only_after_all_gates_pass(self):
        cand = candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1")
        evidence = AdmissionEvidence(
            kukulu_worker_admitted=True,
            private_route_verified=True,
            cpu_percent=35.0,
            cpu_sample_age_seconds=1.0,
            max_cpu_percent=70.0,
            memory_available_gib=128.0,
            scratch_free_gib=200.0,
            io_psi_some_avg10=0.1,
            io_psi_full_avg10=0.0,
            d_state_processes=0,
            resource_sample_age_seconds=1.0,
        )
        result = validate_candidate(cand, identity("i-1"), Capability.COMPUTE, evidence)
        self.assertTrue(result.eligible, result.reason)

    def test_stale_cpu_telemetry_is_rejected(self):
        cand = candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1")
        evidence = AdmissionEvidence(
            kukulu_worker_admitted=True,
            private_route_verified=True,
            cpu_percent=20.0,
            cpu_sample_age_seconds=30.0,
            max_cpu_sample_age_seconds=10.0,
        )
        result = validate_candidate(cand, identity("i-1"), Capability.COMPUTE, evidence)
        self.assertFalse(result.eligible)
        self.assertIn("stale", result.reason)

    def test_cpu_policy_limits_cannot_be_relaxed_by_evidence(self):
        cand = candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1")
        raised_cpu_ceiling = AdmissionEvidence(
            kukulu_worker_admitted=True,
            private_route_verified=True,
            cpu_percent=69.0,
            cpu_sample_age_seconds=1.0,
            max_cpu_percent=90.0,
        )
        result = validate_candidate(
            cand, identity("i-1"), Capability.COMPUTE, raised_cpu_ceiling
        )
        self.assertFalse(result.eligible)
        self.assertIn("exceeds policy", result.reason)

        raised_age_limit = AdmissionEvidence(
            kukulu_worker_admitted=True,
            private_route_verified=True,
            cpu_percent=20.0,
            cpu_sample_age_seconds=11.0,
            max_cpu_sample_age_seconds=60.0,
        )
        result = validate_candidate(
            cand, identity("i-1"), Capability.COMPUTE, raised_age_limit
        )
        self.assertFalse(result.eligible)
        self.assertIn("age limit", result.reason)

    def test_build_requires_serial_mauimake_coordinator(self):
        cand = candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1")
        evidence = AdmissionEvidence(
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
            serial_build_coordinator_ready=False,
        )
        result = validate_candidate(cand, identity("i-1"), Capability.BUILD, evidence)
        self.assertFalse(result.eligible)
        self.assertIn("serial MauiMake", result.reason)

    def test_plain_string_build_capability_cannot_bypass_serial_gate(self):
        cand = candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1")
        evidence = AdmissionEvidence(
            kukulu_worker_admitted=True,
            private_route_verified=True,
            cpu_percent=20.0,
            cpu_sample_age_seconds=1.0,
            serial_build_coordinator_ready=False,
        )
        result = validate_candidate(cand, identity("i-1"), "build", evidence)
        self.assertFalse(result.eligible)
        self.assertIn("Capability enum", result.reason)

    def test_non_boolean_authorization_evidence_fails_closed(self):
        cand = candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1")
        evidence = AdmissionEvidence(
            kukulu_worker_admitted="yes",
            private_route_verified=True,
            cpu_percent=20.0,
            cpu_sample_age_seconds=1.0,
        )
        result = validate_candidate(cand, identity("i-1"), Capability.COMPUTE, evidence)
        self.assertFalse(result.eligible)
        self.assertIn("must be a boolean", result.reason)

    def test_invalid_evidence_type_fails_closed(self):
        cand = candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, "i-1")
        result = validate_candidate(cand, identity("i-1"), Capability.COMPUTE, {})
        self.assertFalse(result.eligible)
        self.assertIn("admission evidence", result.reason)

    def test_x48_is_not_an_x24_roster_slot(self):
        result = validate_candidate(
            Candidate("x48", "hub", identity("i-8")),
            identity("i-8"),
            Capability.COMPUTE,
        )
        self.assertFalse(result.eligible)
        self.assertIn("not a pinned x24", result.reason)

    def test_imds_parser_requires_vpc_and_subnet_metadata(self):
        parsed = InstanceIdentity.from_imds(
            {
                "instanceId": "i-abc",
                "instanceType": "m8gd.24xlarge",
                "availabilityZone": "us-east-2b",
                "privateIp": "10.0.0.7",
            },
            {"vpc-id": "vpc-abc", "subnet-id": "subnet-abc"},
        )
        self.assertEqual(parsed.instance_id, "i-abc")
        self.assertEqual(parsed.vpc_id, "vpc-abc")
        self.assertEqual(parsed.subnet_id, "subnet-abc")
        self.assertEqual(parsed.missing_fields(), ())


if __name__ == "__main__":
    unittest.main()
