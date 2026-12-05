import json
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

from dss_profile_bounds_pipeline import derive, load_input


BASE = {
    "schema": "dss-profile-bounds-input-v1",
    "inputs": {
        "witness_velocity_lower": "1",
        "gradient_decay_upper": "1",
        "period_upper": "1",
        "vorticity_tail_upper": "1",
        "tail_onset_radius_upper": "1",
        "stability_error_upper": "1",
        "stability_rate_lower": "1",
        "stability_start_time_lower": "0",
    },
}


class PipelineTests(unittest.TestCase):
    def test_exact_outputs(self):
        result = derive({k: Fraction(v) for k, v in BASE["inputs"].items()}, bits=32)
        self.assertEqual(result["profile_enstrophy_lower"], "1/256")
        self.assertEqual(result["profile_gradient_lower_dyadic"], "1/16")
        self.assertEqual(result["local_ball_radius_integer"], 6437)
        self.assertEqual(result["stability_similarity_time_onset"], "31")
        self.assertEqual(result["input_status"], "caller_supplied_not_independently_verified")

    def test_reject_duplicate_json_keys(self):
        payload = '{"schema":"dss-profile-bounds-input-v1","schema":"dss-profile-bounds-input-v1","inputs":{}}'
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False) as f:
            f.write(payload)
            path = f.name
        try:
            with self.assertRaises(ValueError):
                load_input(path)
        finally:
            Path(path).unlink()

    def test_reject_float_json(self):
        payload = json.loads(json.dumps(BASE))
        payload["inputs"]["witness_velocity_lower"] = 1.0
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False) as f:
            json.dump(payload, f)
            path = f.name
        try:
            with self.assertRaises(ValueError):
                load_input(path)
        finally:
            Path(path).unlink()

    def test_reject_noncanonical_rational(self):
        payload = json.loads(json.dumps(BASE))
        payload["inputs"]["witness_velocity_lower"] = "2/2"
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False) as f:
            json.dump(payload, f)
            path = f.name
        try:
            with self.assertRaises(ValueError):
                load_input(path)
        finally:
            Path(path).unlink()

    def test_reject_missing_or_extra_fields(self):
        inputs = {k: Fraction(v) for k, v in BASE["inputs"].items()}
        with self.assertRaises(ValueError):
            derive({k: v for k, v in inputs.items() if k != "period_upper"})
        with self.assertRaises(ValueError):
            derive({**inputs, "extra": Fraction(1)})


if __name__ == "__main__":
    unittest.main()
