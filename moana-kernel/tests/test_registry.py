import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

KERNEL_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KERNEL_ROOT))

from registry import validate_pack  # noqa: E402


PACK = KERNEL_ROOT / "packs" / "navier_stokes" / "finite_window_enstrophy"


class KernelRegistryTests(unittest.TestCase):
    def copy_pack(self, destination: Path) -> Path:
        target = destination / "pack"
        shutil.copytree(PACK, target)
        return target

    def test_pack_hashes_validate_but_execution_is_denied(self):
        report = validate_pack(PACK)
        self.assertTrue(report["manifest_valid"], report["errors"])
        self.assertTrue(report["artifact_hashes_valid"], report["errors"])
        self.assertFalse(report["execution_allowed"])
        self.assertFalse(report["dispatch_authorized"])
        self.assertEqual(report["trust_state"], "unsigned-development")

    def test_hash_mismatch_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            pack = self.copy_pack(Path(temp))
            manifest_path = pack / "manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest["artifacts"][0]["sha256"] = "0" * 64
            manifest_path.write_text(json.dumps(manifest))
            report = validate_pack(pack)
            self.assertFalse(report["artifact_hashes_valid"])
            self.assertFalse(report["execution_allowed"])

    def test_path_traversal_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            pack = self.copy_pack(Path(temp))
            manifest_path = pack / "manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest["artifacts"][0]["path"] = "../outside.py"
            manifest_path.write_text(json.dumps(manifest))
            report = validate_pack(pack)
            self.assertFalse(report["manifest_valid"])
            self.assertFalse(report["execution_allowed"])

    def test_remote_dispatch_capability_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            pack = self.copy_pack(Path(temp))
            manifest_path = pack / "manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest["capabilities"].append("remote-dispatch")
            manifest_path.write_text(json.dumps(manifest))
            report = validate_pack(pack)
            self.assertFalse(report["manifest_valid"])
            self.assertFalse(report["dispatch_authorized"])

    def test_duplicate_manifest_keys_fail_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            pack = self.copy_pack(Path(temp))
            manifest_path = pack / "manifest.json"
            raw = manifest_path.read_text()
            needle = '"pack_id": "navier-stokes.finite-window-enstrophy",'
            self.assertIn(needle, raw)
            manifest_path.write_text(raw.replace(
                needle,
                needle + '\n  "pack_id": "navier-stokes.finite-window-enstrophy",',
                1,
            ))
            report = validate_pack(pack)
            self.assertFalse(report["manifest_valid"])
            self.assertFalse(report["execution_allowed"])
            self.assertTrue(any("duplicate JSON key" in error for error in report["errors"]))

    def test_runtime_execution_flag_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            pack = self.copy_pack(Path(temp))
            manifest_path = pack / "manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest["runtime_execution"] = True
            manifest_path.write_text(json.dumps(manifest))
            report = validate_pack(pack)
            self.assertFalse(report["manifest_valid"])
            self.assertFalse(report["execution_allowed"])


if __name__ == "__main__":
    unittest.main()
