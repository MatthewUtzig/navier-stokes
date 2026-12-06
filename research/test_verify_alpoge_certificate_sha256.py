import hashlib
from pathlib import Path
import tempfile
import unittest

from verify_alpoge_certificate_sha256 import verify_certificate


class CertificateHashTests(unittest.TestCase):
    def test_matching_artifact(self):
        payload = b"synthetic certificate fixture\x00" * 100
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.bin"
            path.write_bytes(payload)
            expected = hashlib.sha256(payload).hexdigest()
            self.assertEqual(verify_certificate(path, expected), ("match", expected))

    def test_mismatching_artifact(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.bin"
            path.write_bytes(b"not the expected certificate")
            self.assertEqual(verify_certificate(path, "0" * 64)[0], "mismatch")

    def test_missing_artifact(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.bin"
            self.assertEqual(verify_certificate(path), ("unavailable", None))


if __name__ == "__main__":
    unittest.main()
