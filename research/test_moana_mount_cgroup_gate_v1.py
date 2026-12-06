import unittest

from moana_mount_cgroup_gate_v1 import evaluate_resource_snapshot, evaluate_snapshot_pair


def snapshot():
    return {
        "resource_receipt_verified": True,
        "worker_id": "x24-01",
        "worker_boot_id": "boot-abc",
        "task_lease_id": "lease-123",
        "sequence": 10,
        "monotonic_time_seconds": 100.0,
        "resource_snapshot_sha256": "a" * 64,
        "mounts": [
            {"mountpoint": "/", "mount_id": 1, "device": "nvme0n1p1",
             "filesystem": "ext4", "read_only": False,
             "available_bytes": 10_000_000_000, "free_inodes": 100_000},
            {"mountpoint": "/home", "mount_id": 2, "device": "nvme1n1",
             "filesystem": "ext4", "read_only": False,
             "available_bytes": 20_000_000_000, "free_inodes": 200_000},
            {"mountpoint": "/dev/shm", "mount_id": 3, "device": "tmpfs",
             "filesystem": "tmpfs", "read_only": False,
             "available_bytes": 4_000_000_000, "free_inodes": 50_000},
        ],
        "cgroup_v2": {
            "cpu_max": "200000 100000",
            "cpuset_cpus_effective": "0-7",
            "memory_current_bytes": 2_000_000,
            "memory_max_bytes": 10_000_000,
            "pids_current": 20,
            "pids_max": 200,
        },
    }


def policy():
    return {
        "required_paths": ["/", "/home/user/repo", "/dev/shm"],
        "minimum_free_bytes_by_path": {
            "/": 1_000_000_000,
            "/home/user/repo": 2_000_000_000,
            "/dev/shm": 500_000_000,
        },
        "minimum_free_inodes_by_path": {
            "/": 1_000,
            "/home/user/repo": 2_000,
            "/dev/shm": 500,
        },
        "expected_mountpoints_by_path": {
            "/": "/",
            "/home/user/repo": "/home",
            "/dev/shm": "/dev/shm",
        },
        "requested_cpu_slots": 2,
        "minimum_memory_headroom_bytes": 4_000_000,
        "minimum_pids_headroom": 50,
    }


class MountCgroupGateTests(unittest.TestCase):
    def test_valid_snapshot_resolves_longest_prefix_mount(self):
        admitted, reasons, derived = evaluate_resource_snapshot(snapshot(), policy())
        self.assertTrue(admitted, reasons)
        self.assertEqual(derived["effective_cpu_capacity"], 2.0)
        self.assertEqual(derived["resolved_mounts"]["/home/user/repo"]["mount_id"], 2)

    def test_missing_home_mount_fails_closed(self):
        s = snapshot()
        s["mounts"] = [m for m in s["mounts"] if m["mountpoint"] != "/home"]
        admitted, reasons, _ = evaluate_resource_snapshot(s, policy())
        self.assertFalse(admitted)
        self.assertIn("required_path_mount_identity_mismatch:/home/user/repo", reasons)

    def test_full_home_mount_and_inode_exhaustion_are_rejected(self):
        s = snapshot()
        s["mounts"][1]["available_bytes"] = 1
        s["mounts"][1]["free_inodes"] = 0
        admitted, reasons, _ = evaluate_resource_snapshot(s, policy())
        self.assertFalse(admitted)
        self.assertIn("mount_bytes_below_minimum:/home/user/repo", reasons)
        self.assertIn("mount_inodes_below_minimum:/home/user/repo", reasons)

    def test_cpu_quota_and_cpuset_intersection_is_enforced(self):
        s = snapshot()
        s["cgroup_v2"]["cpu_max"] = "100000 100000"
        admitted, reasons, derived = evaluate_resource_snapshot(s, policy())
        self.assertFalse(admitted)
        self.assertEqual(derived["effective_cpu_capacity"], 1.0)
        self.assertIn("cgroup_cpu_capacity_insufficient", reasons)

    def test_unlimited_or_missing_memory_and_pids_fail_closed(self):
        s = snapshot()
        s["cgroup_v2"]["memory_max_bytes"] = "max"
        s["cgroup_v2"]["pids_max"] = None
        admitted, reasons, _ = evaluate_resource_snapshot(s, policy())
        self.assertFalse(admitted)
        self.assertIn("cgroup_memory_headroom_invalid", reasons)
        self.assertIn("cgroup_pids_headroom_invalid", reasons)

    def test_unverified_mount_and_bad_hash_fail_closed(self):
        s = snapshot()
        s["resource_receipt_verified"] = False
        s["resource_snapshot_sha256"] = "not-a-hash"
        s["mounts"][1]["read_only"] = True
        admitted, reasons, _ = evaluate_resource_snapshot(s, policy())
        self.assertFalse(admitted)
        self.assertIn("resource_receipt_not_verified", reasons)
        self.assertIn("resource_snapshot_hash_invalid", reasons)
        self.assertIn("mount_not_verified_writable:/home", reasons)

    def test_snapshot_pair_requires_same_boot_lease_and_increasing_sequence(self):
        first, second = snapshot(), snapshot()
        second["sequence"] = 11
        second["monotonic_time_seconds"] = 104.0
        ok, reasons = evaluate_snapshot_pair(first, second, {
            "minimum_snapshot_gap_seconds": 1.0,
            "maximum_snapshot_gap_seconds": 10.0,
            "current_monotonic_time_seconds": 105.0,
            "maximum_snapshot_age_seconds": 2.0,
        })
        self.assertTrue(ok, reasons)
        second["worker_boot_id"] = "new-boot"
        ok, reasons = evaluate_snapshot_pair(first, second, {
            "minimum_snapshot_gap_seconds": 1.0,
            "maximum_snapshot_gap_seconds": 10.0,
            "current_monotonic_time_seconds": 105.0,
            "maximum_snapshot_age_seconds": 2.0,
        })
        self.assertFalse(ok)
        self.assertIn("snapshot_pair_binding_mismatch:worker_boot_id", reasons)


    def test_noncanonical_mount_path_is_rejected(self):
        s = snapshot()
        s["mounts"][1]["mountpoint"] = "/home/../home"
        admitted, reasons, _ = evaluate_resource_snapshot(s, policy())
        self.assertFalse(admitted)
        self.assertIn("mountpoint_invalid_or_duplicate", reasons)

    def test_stale_resource_snapshot_pair_is_rejected(self):
        first, second = snapshot(), snapshot()
        second["sequence"] = 11
        second["monotonic_time_seconds"] = 104.0
        ok, reasons = evaluate_snapshot_pair(first, second, {
            "minimum_snapshot_gap_seconds": 1.0,
            "maximum_snapshot_gap_seconds": 10.0,
            "current_monotonic_time_seconds": 200.0,
            "maximum_snapshot_age_seconds": 5.0,
        })
        self.assertFalse(ok)
        self.assertIn("resource_snapshot_stale", reasons)


if __name__ == "__main__":
    unittest.main()
