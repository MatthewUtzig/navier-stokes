import tempfile
import unittest
from pathlib import Path

from moana_x24_readonly_mount_cgroup_preflight_v1 import (
    cgroup_snapshot, cpu_set_count, parse_limit, parse_mountinfo, resolve_mount, valid_cpu_set,
)


class PreflightParserTests(unittest.TestCase):
    def test_mountinfo_and_longest_prefix(self):
        raw = (
            "36 25 0:32 / / rw,relatime - ext4 /dev/root rw\n"
            "37 36 0:33 / /home rw,relatime - ext4 /dev/home rw\n"
            "38 37 0:34 / /home/ubuntu/scratch rw,nosuid - xfs /dev/nvme1n1 rw\n"
        )
        mounts = parse_mountinfo(raw)
        self.assertEqual(resolve_mount("/home/ubuntu/file", mounts)["mount_id"], 37)
        self.assertEqual(resolve_mount("/home/ubuntu/scratch/out", mounts)["mount_id"], 38)
        self.assertEqual(resolve_mount("/etc/hosts", mounts)["mount_id"], 36)

    def test_mountinfo_decodes_escaped_space(self):
        mounts = parse_mountinfo("40 25 0:40 / /my\\040home rw - ext4 /dev/x rw\n")
        self.assertEqual(mounts[0]["mountpoint"], "/my home")

    def test_cgroup_v2_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "worker"
            base.mkdir()
            values = {
                "cpu.max": "200000 100000",
                "cpuset.cpus.effective": "0-1",
                "memory.current": "4096",
                "memory.max": "1048576",
                "pids.current": "7",
                "pids.max": "128",
            }
            for name, value in values.items():
                (base / name).write_text(value)
            result = cgroup_snapshot("0::/worker\n", tmp)
            self.assertTrue(result["valid"])
            self.assertEqual(result["cpu_quota"], 200000)
            self.assertEqual(result["cpu_period"], 100000)
            self.assertEqual(result["effective_cpu_capacity"], 2.0)
            self.assertEqual(result["memory_current_bytes"], 4096)
            self.assertEqual(result["pids_max"], 128)

    def test_malformed_cgroup_capacity_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "worker"
            base.mkdir()
            values = {
                "cpu.max": "broken",
                "cpuset.cpus.effective": "0-x",
                "memory.current": "4096",
                "memory.max": "max",
                "pids.current": "7",
                "pids.max": "128",
            }
            for name, value in values.items():
                (base / name).write_text(value)
            self.assertFalse(cgroup_snapshot("0::/worker\\n", tmp)["valid"])

    def test_cpu_set_parser_is_strict(self):
        self.assertTrue(valid_cpu_set("0-3,5,7-8"))
        self.assertEqual(cpu_set_count("0-3,5,7-8"), 7)
        self.assertFalse(valid_cpu_set(""))
        self.assertFalse(valid_cpu_set("0-x"))
        self.assertFalse(valid_cpu_set("3-1"))
        self.assertIsNone(cpu_set_count("1,1"))

    def test_unlimited_limit_is_not_a_parse_error(self):
        self.assertIsNone(parse_limit("max"))
        self.assertEqual(parse_limit("100"), 100)
        self.assertIsNone(parse_limit("-1"))
        self.assertIsNone(parse_limit("bad"))


if __name__ == "__main__":
    unittest.main()
