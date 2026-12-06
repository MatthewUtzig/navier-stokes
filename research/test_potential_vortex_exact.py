"""Standard-library exact-rational regression tests; no SymPy dependency."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_potential_vortex_exact import verify


class ExactPotentialVortexTests(unittest.TestCase):
    def test_exact_rational_identities(self):
        result = verify()
        self.assertEqual(result["arithmetic"], "fractions.Fraction (exact rational)")
        self.assertEqual(result["sample_count"], 4)
        self.assertTrue(all(result["checks"].values()))

    def test_smooth_core_still_has_logarithmically_infinite_energy(self):
        result = verify()
        self.assertIn("log((R^2+a^2)/a^2)", result["smooth_core_energy_per_axial_length_zero_to_R"])
        self.assertIn("log(R/epsilon)", result["potential_vortex_energy_per_axial_length_epsilon_to_R"])

    def test_scope_is_not_overstated(self):
        result = verify()
        self.assertIn("finite samples", result["limitations"][0])
        self.assertIn("infinite three-dimensional kinetic energy", result["limitations"][2])
        self.assertIn("no unforced finite-energy blowup", result["limitations"][3])


if __name__ == "__main__":
    unittest.main()
