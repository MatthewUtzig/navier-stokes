import contextlib
import io
import json
import unittest
from fractions import Fraction

from check_dss_profile_to_physical_finite_lorentz_growth import main


class PhysicalFiniteLorentzGrowthCheckerTests(unittest.TestCase):
    def test_exact_rational_synthetic_fixture_passes(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            main()
        report = json.loads(output.getvalue())
        self.assertEqual(report["status"], "PASS")
        self.assertTrue(report["synthetic_fixture"])
        self.assertGreater(Fraction(report["L0_lower"]), 0)
        self.assertGreater(Fraction(report["phase_set_measure_lower"]), 0)


if __name__ == "__main__":
    unittest.main()
