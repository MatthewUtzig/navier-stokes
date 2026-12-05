import tempfile
import unittest

from moana.fleet_identity_guard import (
    Candidate,
    Capability,
    FleetRole,
    InstanceIdentity,
    validate_candidate,
)
from moana.resource_probe import (
    ResourceSnapshot,
    count_d_state_processes,
    cpu_busy_percent,
    parse_cpu_stat,
    parse_io_psi_avg10,
    parse_memory_available_gib,
    scratch_free_gib,
)


class ResourceProbeTests(unittest.TestCase):
    def test_parse_cpu_stat_and_busy_percent(self):
        first = parse_cpu_stat("cpu 100 20 30 400 10 5 5 0 2 3\n")
        second = parse_cpu_stat("cpu 120 20 40 450 10 5 5 20 2 3\n")
        self.assertEqual(first, (570, 410))
        self.assertEqual(cpu_busy_percent(first, second), 50.0)

    def test_cpu_counter_regression_fails_closed(self):
        with self.assertRaises(ValueError):
            cpu_busy_percent((100, 80), (90, 70))
        with self.assertRaises(ValueError):
            cpu_busy_percent((100, 80), (110, 95))

    def test_parse_both_io_psi_lines(self):
        text = (
            "some avg10=4.25 avg60=2.00 avg300=1.00 total=123\n"
            "full avg10=0.75 avg60=0.25 avg300=0.10 total=12\n"
        )
        self.assertEqual(parse_io_psi_avg10(text), (4.25, 0.75))

    def test_missing_or_invalid_io_psi_fails_closed(self):
        with self.assertRaises(ValueError):
            parse_io_psi_avg10("some avg10=1.0 avg60=1.0 avg300=1.0 total=1\n")
        with self.assertRaises(ValueError):
            parse_io_psi_avg10(
                "some avg10=101 avg60=1 avg300=1 total=1\n"
                "full avg10=0 avg60=1 avg300=1 total=1\n"
            )

    def test_parse_mem_available(self):
        value = parse_memory_available_gib(
            "MemTotal: 1048576 kB\nMemAvailable: 524288 kB\n"
        )
        self.assertEqual(value, 0.5)

    def test_count_d_state_with_parentheses_in_command(self):
        texts = [
            "101 (python worker) S 1 2 3 4 5",
            "102 (name ) with ) parens) D 1 2 3 4 5",
            "103 (blocked io) D 1 2 3 4 5",
        ]
        self.assertEqual(count_d_state_processes(texts), 2)

    def test_scratch_free_space_uses_available_blocks(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertGreater(scratch_free_gib(directory), 0.0)

    def test_snapshot_does_not_claim_external_authorization(self):
        snapshot = ResourceSnapshot(
            hostname="worker",
            sampled_at_unix=1.0,
            cpu_sampled_at_unix=0.9,
            cpu_percent=20.0,
            cpu_sample_age_seconds=0.1,
            memory_available_gib=128.0,
            scratch_free_gib=200.0,
            io_psi_some_avg10=0.1,
            io_psi_full_avg10=0.0,
            d_state_processes=0,
            resource_sample_age_seconds=0.2,
        )
        evidence = snapshot.to_admission_evidence(now_unix=1.2)
        self.assertFalse(evidence.kukulu_worker_admitted)
        self.assertFalse(evidence.private_route_verified)
        self.assertFalse(evidence.serial_build_coordinator_ready)
        self.assertEqual(evidence.scratch_free_gib, 200.0)
        self.assertEqual(evidence.d_state_processes, 0)
        self.assertAlmostEqual(evidence.cpu_sample_age_seconds, 0.3)
        self.assertAlmostEqual(evidence.resource_sample_age_seconds, 0.2)

    def test_reused_snapshot_ages_from_sample_timestamps(self):
        snapshot = ResourceSnapshot(
            hostname="worker",
            sampled_at_unix=10.0,
            cpu_sampled_at_unix=9.5,
            cpu_percent=20.0,
            cpu_sample_age_seconds=0.5,
            memory_available_gib=128.0,
            scratch_free_gib=200.0,
            io_psi_some_avg10=0.1,
            io_psi_full_avg10=0.0,
            d_state_processes=0,
            resource_sample_age_seconds=0.0,
        )
        fresh = snapshot.to_admission_evidence(now_unix=10.5)
        replayed = snapshot.to_admission_evidence(now_unix=25.0)
        self.assertAlmostEqual(fresh.cpu_sample_age_seconds, 1.0)
        self.assertAlmostEqual(fresh.resource_sample_age_seconds, 0.5)
        self.assertAlmostEqual(replayed.cpu_sample_age_seconds, 15.5)
        self.assertAlmostEqual(replayed.resource_sample_age_seconds, 15.0)

    def test_replayed_snapshot_cannot_authorize_compute(self):
        identity = InstanceIdentity(
            instance_id="i-1",
            instance_type="test-x24-type",
            vpc_id="vpc-test",
            subnet_id="subnet-test",
            availability_zone="us-east-2b",
            private_ip="10.0.0.1",
        )
        snapshot = ResourceSnapshot(
            hostname="worker",
            sampled_at_unix=10.0,
            cpu_sampled_at_unix=9.5,
            cpu_percent=20.0,
            cpu_sample_age_seconds=0.5,
            memory_available_gib=128.0,
            scratch_free_gib=200.0,
            io_psi_some_avg10=0.1,
            io_psi_full_avg10=0.0,
            d_state_processes=0,
            resource_sample_age_seconds=0.0,
        )
        evidence = snapshot.to_admission_evidence(
            now_unix=25.0,
            kukulu_worker_admitted=True,
            private_route_verified=True,
        )
        candidate = Candidate("x24-01", FleetRole.CONDITIONAL_COMPUTE, identity)
        result = validate_candidate(candidate, identity, Capability.COMPUTE, evidence)
        self.assertFalse(result.eligible)
        self.assertIn("CPU telemetry is stale", result.reason)

    def test_future_sample_timestamp_fails_closed(self):
        snapshot = ResourceSnapshot(
            hostname="worker",
            sampled_at_unix=10.0,
            cpu_sampled_at_unix=9.5,
            cpu_percent=20.0,
            cpu_sample_age_seconds=0.5,
            memory_available_gib=128.0,
            scratch_free_gib=200.0,
            io_psi_some_avg10=0.1,
            io_psi_full_avg10=0.0,
            d_state_processes=0,
            resource_sample_age_seconds=0.0,
        )
        with self.assertRaisesRegex(ValueError, "future"):
            snapshot.to_admission_evidence(now_unix=9.0)


if __name__ == "__main__":
    unittest.main()
