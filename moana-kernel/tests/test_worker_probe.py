import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from worker_probe import collect_snapshot, _count_d_state_processes, _observed_mount


class WorkerProbeTests(unittest.TestCase):
    def make_proc(self, root: Path) -> Path:
        (root / "pressure").mkdir(parents=True)
        (root / "meminfo").write_text("MemTotal: 1000000 kB\nMemAvailable: 524288 kB\n")
        (root / "pressure" / "cpu").write_text(
            "some avg10=7.25 avg60=1.00 avg300=0.50 total=100\n"
        )
        (root / "pressure" / "io").write_text(
            "some avg10=3.50 avg60=1.00 avg300=0.50 total=200\n"
            "full avg10=0.75 avg60=0.10 avg300=0.05 total=20\n"
        )
        (root / "loadavg").write_text("3.0 2.0 1.0 1/100 1234\n")
        (root / "self").mkdir()
        return root

    def test_collects_untrusted_resource_observations(self):
        with tempfile.TemporaryDirectory() as td:
            root = self.make_proc(Path(td) / "proc")
            scratch = Path(td) / "scratch"
            scratch.mkdir()
            shm = Path(td) / "shm"
            shm.mkdir()
            mountinfo = Path(td) / "mountinfo"
            mountinfo.write_text(
                "1 0 8:1 / / rw - ext4 /dev/root rw\n"
                "2 1 8:2 / /tmp rw - xfs /dev/scratch rw\n"
                f"3 1 0:99 / {shm} rw - tmpfs tmpfs rw\n"
            )
            with (
                patch("worker_probe.shutil.disk_usage",
                      return_value=SimpleNamespace(total=128 * 1024**3, used=64 * 1024**3, free=64 * 1024**3)),
                patch("worker_probe.os.statvfs", return_value=SimpleNamespace(f_bavail=1024, f_frsize=1024**2)),
            ):
                result = collect_snapshot(
                    scratch, proc_root=root, mountinfo_path=mountinfo,
                    root_path=root, home_path=scratch, shm_path=shm,
                    cpu_count=4, load1=3.0, observed_at_utc="2026-12-05T00:00:00Z",
                )
            self.assertEqual(result["schema"], "moana.raw-worker-observation.v2")
            self.assertEqual(result["trust"], "unattested_local_observation")
            self.assertEqual(result["load1_per_vcpu_observed"], 0.75)
            self.assertEqual(result["available_memory_gib_observed"], 0.5)
            self.assertEqual(result["cpu_psi_some_avg10_percent_observed"], 7.25)
            self.assertEqual(result["io_psi_some_avg10_percent_observed"], 3.5)
            self.assertEqual(result["io_psi_full_avg10_percent_observed"], 0.75)
            self.assertEqual(result["scratch_free_gib_observed"], 64)
            self.assertEqual(result["root_disk_used_pct_observed"], 50.0)
            self.assertEqual(result["home_disk_used_pct_observed"], 50.0)
            self.assertEqual(result["shm_free_bytes_observed"], 1024**3)
            self.assertEqual(result["shm_mount_observation"]["mountpoint_observed"], str(shm))
            self.assertEqual(result["shm_mount_observation"]["filesystem_type_observed"], "tmpfs")
            self.assertEqual(result["admission_decision"], "not_authorized")

    def test_d_state_parser_handles_parentheses_in_comm(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "101").mkdir()
            (root / "102").mkdir()
            (root / "101" / "stat").write_text("101 (worker (nested)) D 1 2 3\n")
            (root / "102" / "stat").write_text("102 (python worker) R 1 2 3\n")
            self.assertEqual(_count_d_state_processes(root), 1)

    def test_partial_process_table_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "123").mkdir()
            self.assertIsNone(_count_d_state_processes(root))

    def test_mount_observation_chooses_longest_matching_mountpoint(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            target = root / "mnt" / "scratch" / "job"
            target.mkdir(parents=True)
            mountinfo = root / "mountinfo"
            mountinfo.write_text(
                f"1 0 8:1 / / rw - ext4 /dev/root rw\n"
                f"2 1 8:2 / {root}/mnt rw - xfs /dev/data rw\n"
                f"3 2 8:3 / {root}/mnt/scratch rw - ext4 /dev/scratch rw\n"
            )
            observed = _observed_mount(target, mountinfo)
            self.assertEqual(observed["mountpoint_observed"], str(root / "mnt" / "scratch"))
            self.assertEqual(observed["filesystem_type_observed"], "ext4")

    def test_missing_pressure_and_meminfo_remain_missing(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            scratch = root / "scratch"
            scratch.mkdir()
            with (
                patch("worker_probe.shutil.disk_usage", return_value=SimpleNamespace(free=0)),
                patch("worker_probe.os.statvfs", side_effect=OSError),
            ):
                result = collect_snapshot(
                    scratch, proc_root=root, mountinfo_path=root / "missing",
                    cpu_count=4, load1=1.0,
                )
            self.assertIsNone(result["available_memory_gib_observed"])
            self.assertIsNone(result["cpu_psi_some_avg10_percent_observed"])
            self.assertIsNone(result["io_psi_some_avg10_percent_observed"])
            self.assertEqual(result["d_state_processes_observed"], 0)
            self.assertIsNone(result["scratch_mount_observation"])
            self.assertIsNone(result["root_disk_used_pct_observed"])
            self.assertIsNone(result["home_disk_used_pct_observed"])
            self.assertIsNone(result["shm_free_bytes_observed"])

    def test_invalid_shared_memory_stat_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            root = self.make_proc(Path(td) / "proc")
            scratch = Path(td) / "scratch"
            scratch.mkdir()
            shm = Path(td) / "shm"
            shm.mkdir()
            for stat in (
                SimpleNamespace(f_bavail=-1, f_frsize=4096),
                SimpleNamespace(f_bavail=1, f_frsize=0),
            ):
                with (
                    self.subTest(stat=stat),
                    patch("worker_probe.os.statvfs", return_value=stat),
                    patch("worker_probe.shutil.disk_usage", return_value=SimpleNamespace(free=0)),
                ):
                    result = collect_snapshot(scratch, proc_root=root, shm_path=shm, cpu_count=2, load1=0.5)
                    self.assertIsNone(result["shm_free_bytes_observed"])

    def test_probe_never_emits_trusted_attestation_fields(self):
        forbidden = {
            "worker_id", "registered", "identity_attestation_verified",
            "signed_heartbeat_verified", "private_route_verified",
            "private_application_handshake", "transfer_cost_path_verified",
            "scratch_mount_verified", "active_jobs", "cpu_slots_available",
            "plugin_abi_compatible", "kernel_sha256_verified", "dispatch_enabled",
        }
        with tempfile.TemporaryDirectory() as td:
            root = self.make_proc(Path(td) / "proc")
            scratch = Path(td) / "scratch"
            scratch.mkdir()
            with patch("worker_probe.shutil.disk_usage",
                       return_value=SimpleNamespace(free=1024**3)):
                result = collect_snapshot(scratch, proc_root=root, cpu_count=2, load1=0.5)
            self.assertTrue(forbidden.isdisjoint(result))
            self.assertEqual(result["admission_decision"], "not_authorized")


if __name__ == "__main__":
    unittest.main()
