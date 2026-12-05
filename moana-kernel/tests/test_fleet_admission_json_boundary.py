import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import importlib.util
spec = importlib.util.spec_from_file_location("strict_fleet_admission", Path(__file__).resolve().parents[1] / "fleet_admission.py")
assert spec is not None and spec.loader is not None
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

BAD_DOCUMENTS = [
    ('{"x":1,"x":2}', "duplicate JSON object key"),
    ('{"outer":{"x":1,"x":1}}', "duplicate JSON object key"),
    (r'{"x":1,"\u0078":2}', "duplicate JSON object key"),
    ('{"x":NaN}', "non-finite JSON numeric constant"),
    ('{"x":Infinity}', "non-finite JSON numeric constant"),
    ('{"x":-Infinity}', "non-finite JSON numeric constant"),
    ('{"x":1e400}', "round-trip"),
    ('{"x":1e-400}', "round-trip"),
    ('{"x":70.000000000000000001}', "round-trip"),
]


class StrictJsonBoundaryTests(unittest.TestCase):
    def test_duplicate_nonfinite_and_lossy_numeric_claims_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            for raw, reason in BAD_DOCUMENTS:
                with self.subTest(raw=raw):
                    path.write_text(raw, encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, reason):
                        module._load_json(path)

    def test_ordinary_decimals_and_same_key_in_distinct_objects(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            path.write_text('{"a":{"x":0.1},"b":{"x":7e1},"c":1.000,"d":-0.0}', encoding="utf-8")
            self.assertEqual(module._load_json(path),
                             {"a":{"x":0.1},"b":{"x":70.0},"c":1.0,"d":-0.0})

    def test_invalid_input_cli_returns_structured_denial(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.json"
            path.write_text('{"x":1,"x":2}', encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                result = module.main([str(path), str(path)])
            self.assertEqual(result, 2)
            report = json.loads(out.getvalue())
            self.assertFalse(report["preflight_passed"])
            self.assertFalse(report["admitted"])
            self.assertFalse(report["dispatch_ready"])
            self.assertFalse(report["fenced_lease_verified"])
            self.assertEqual(report["eligible_worker_ids"], [])
            self.assertEqual(report["preflight_eligible_worker_ids"], [])
            self.assertIn("duplicate JSON object key", report["error"])


if __name__ == "__main__":
    unittest.main()
