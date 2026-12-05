import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.moana_x24_fleet.verify_release_manifest import verify_release_manifest


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_manifest(root: Path, files: dict[str, str], *, raw: str | None = None) -> None:
    if raw is None:
        raw = json.dumps({"release_id": "test-release", "source_commit": "abc123", "files": files})
    (root / "RELEASE_MANIFEST.json").write_text(raw, encoding="utf-8")


class ReleaseManifestTests(unittest.TestCase):
    def test_valid_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            payload = b"pinned source"
            (root / "worker.py").write_bytes(payload)
            write_manifest(root, {"worker.py": digest(payload)})
            report = verify_release_manifest(root)
            self.assertTrue(report["valid"])
            self.assertEqual(report["verified_count"], 1)
            self.assertEqual(report["mismatches"], [])

    def test_hash_mismatch_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "worker.py").write_bytes(b"modified")
            write_manifest(root, {"worker.py": digest(b"original")})
            report = verify_release_manifest(root)
            self.assertFalse(report["valid"])
            self.assertEqual(report["mismatches"][0]["path"], "worker.py")

    def test_missing_file_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_manifest(root, {"missing.py": digest(b"expected")})
            report = verify_release_manifest(root)
            self.assertFalse(report["valid"])
            self.assertEqual(report["missing"], ["missing.py"])

    def test_path_traversal_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_manifest(root, {"../outside.py": digest(b"x")})
            report = verify_release_manifest(root)
            self.assertFalse(report["valid"])
            self.assertIn("release root", report["invalid"][0]["reason"])

    def test_absolute_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_manifest(root, {"/etc/passwd": digest(b"x")})
            report = verify_release_manifest(root)
            self.assertFalse(report["valid"])
            self.assertTrue(report["invalid"])

    def test_noncanonical_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "worker.py").write_bytes(b"x")
            write_manifest(root, {"./worker.py": digest(b"x")})
            report = verify_release_manifest(root)
            self.assertFalse(report["valid"])
            self.assertTrue(report["invalid"])

    def test_invalid_digest_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "worker.py").write_bytes(b"x")
            write_manifest(root, {"worker.py": "not-a-digest"})
            report = verify_release_manifest(root)
            self.assertFalse(report["valid"])
            self.assertIn("SHA-256", report["invalid"][0]["reason"])

    def test_symlinked_release_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "target.py"
            target.write_bytes(b"pinned")
            link = root / "worker.py"
            try:
                link.symlink_to(target)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks are unavailable")
            write_manifest(root, {"worker.py": digest(b"pinned")})
            report = verify_release_manifest(root)
            self.assertFalse(report["valid"])
            self.assertIn("symlink", report["invalid"][0]["reason"])

    def test_symlinked_parent_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            outside = root / "outside"
            outside.mkdir()
            (outside / "worker.py").write_bytes(b"pinned")
            try:
                (root / "linked").symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("directory symlinks are unavailable")
            write_manifest(root, {"linked/worker.py": digest(b"pinned")})
            report = verify_release_manifest(root)
            self.assertFalse(report["valid"])
            self.assertIn("symlink", report["invalid"][0]["reason"])

    def test_unlisted_file_is_reported_and_strict_mode_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            payload = b"pinned"
            (root / "worker.py").write_bytes(payload)
            (root / "debug.log").write_text("scratch", encoding="utf-8")
            write_manifest(root, {"worker.py": digest(payload)})
            permissive = verify_release_manifest(root)
            strict = verify_release_manifest(root, strict_unlisted=True)
            self.assertTrue(permissive["valid"])
            self.assertEqual(permissive["unlisted"], ["debug.log"])
            self.assertFalse(strict["valid"])

    def test_manifest_cannot_hash_itself(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_manifest(root, {"RELEASE_MANIFEST.json": "0" * 64})
            report = verify_release_manifest(root)
            self.assertFalse(report["valid"])
            self.assertIn("cannot hash itself", report["invalid"][0]["reason"])

    def test_duplicate_json_keys_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw = '{"files":{"worker.py":"' + ("0" * 64) + '","worker.py":"' + ("1" * 64) + '"}}'
            write_manifest(root, {}, raw=raw)
            with self.assertRaisesRegex(ValueError, "duplicate JSON"):
                verify_release_manifest(root)


    def test_manifest_symlink_parent_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            target = root / "release-target"
            target.mkdir()
            payload = b"pinned"
            (target / "worker.py").write_bytes(payload)
            write_manifest(target, {"worker.py": digest(payload)})
            try:
                (root / "release-link").symlink_to(target, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("directory symlinks are unavailable")
            with self.assertRaisesRegex(ValueError, "symlinks"):
                verify_release_manifest(root, "release-link/RELEASE_MANIFEST.json")


if __name__ == "__main__":
    unittest.main()
