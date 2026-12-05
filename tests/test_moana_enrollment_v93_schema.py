import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "moana" / "fleet" / "worker_enrollment_v93.schema.json"


class EnrollmentSchemaTests(unittest.TestCase):
    def test_schema_requires_all_strict_health_fields(self):
        schema = json.loads(SCHEMA.read_text())
        health = schema["properties"]["health"]
        required = set(health["required"])
        expected = {
            "scratch_free_bytes",
            "memory_total_bytes",
            "memory_available_bytes",
            "root_used_percent",
            "cpu_psi_some_avg10",
            "io_psi_some_avg10",
            "io_psi_full_avg10",
            "cpu_busy_pct_5m",
            "d_state_processes",
            "load_1m",
            "cpu_count",
            "telemetry_captured_at",
        }
        self.assertTrue(expected <= required)
        self.assertFalse(health["additionalProperties"])
        self.assertEqual(
            health["properties"]["telemetry_captured_at"]["format"],
            "date-time",
        )

    def test_schema_is_fail_closed_on_unknown_health_fields(self):
        schema = json.loads(SCHEMA.read_text())
        self.assertIs(schema["properties"]["health"]["additionalProperties"], False)


if __name__ == "__main__":
    unittest.main()
