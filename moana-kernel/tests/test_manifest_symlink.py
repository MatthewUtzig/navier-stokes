import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

KERNEL_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KERNEL_ROOT))

from registry import safe_artifact_path, validate_pack  # noqa: E402


PACK = KERNEL_ROOT / "packs" / "navier_stokes" / "finite_window_enstrophy"


class ManifestSymlinkTests(unittest.TestCase):
    def copy_pack(self, destination: Path) -> Path:
        pack = destination / "pack"
        shutil.copytree(PACK, pack)
        return pack

    def test_manifest_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            pack = self.copy_pack(root)
            outside = root / "outside-manifest.json"
            shutil.copy2(pack / "manifest.json", outside)
            (pack / "manifest.json").unlink()
            (pack / "manifest.json").symlink_to(outside)

            report = validate_pack(pack)

            self.assertFalse(report["manifest_valid"])
            self.assertFalse(report["execution_allowed"])
            self.assertTrue(any("safely" in error for error in report["errors"]))

    def test_artifact_symlink_to_outside_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            pack = self.copy_pack(root)
            outside = root / "outside-entrypoint.py"
            outside.write_text("# outside artifact\n", encoding="utf-8")
            entrypoint = pack / "verify.py"
            entrypoint.unlink()
            entrypoint.symlink_to(outside)

            report = validate_pack(pack)

            self.assertFalse(report["artifact_hashes_valid"])
            self.assertFalse(report["execution_allowed"])
            self.assertTrue(any("symlink" in error for error in report["errors"]))

    def test_internal_artifact_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            pack = self.copy_pack(Path(temp))
            alias = pack / "verify-alias.py"
            alias.symlink_to(pack / "verify.py")

            with self.assertRaisesRegex(ValueError, "symlink"):
                safe_artifact_path(pack, "verify-alias.py")

    def test_symlinked_parent_directory_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            pack = self.copy_pack(root)
            outside = root / "outside"
            outside.mkdir()
            payload = outside / "payload.txt"
            payload.write_text("not in pack", encoding="utf-8")
            (pack / "linked").symlink_to(outside, target_is_directory=True)

            manifest_path = pack / "manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["artifacts"].append({
                "path": "linked/payload.txt",
                "sha256": hashlib.sha256(payload.read_bytes()).hexdigest(),
                "role": "supporting-data",
            })
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

            report = validate_pack(pack)

            self.assertFalse(report["artifact_hashes_valid"])
            self.assertTrue(any("symlink" in error for error in report["errors"]))

    def test_noncanonical_relative_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            pack = self.copy_pack(Path(temp))
            with self.assertRaisesRegex(ValueError, "unsafe artifact path"):
                safe_artifact_path(pack, "sub/../verify.py")


if __name__ == "__main__":
    unittest.main()
