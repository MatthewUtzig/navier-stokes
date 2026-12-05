"""Regression tests for the symbolic potential-vortex outer model."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_potential_vortex import verify


class PotentialVortexTests(unittest.TestCase):
    def test_all_symbolic_identities(self):
        report = verify()
        self.assertTrue(all(report["checks"].values()))

    def test_potential_vortex_is_only_axis_exterior_model(self):
        report = verify()
        self.assertIn("away from the singular axis", report["potential_vortex"]["status"])
        self.assertIn("not smooth initial data", report["limitations"][0])

    def test_regularized_core_has_nonzero_viscous_residual(self):
        report = verify()
        self.assertIn("-8*c*a^2*r", report["regularized_core"]["vector_laplacian"])
        self.assertEqual(report["regularized_core"]["critical_balance"], "sigma*a^2 ~ nu, sigma=|a_dot|/a")


if __name__ == "__main__":
    unittest.main()
