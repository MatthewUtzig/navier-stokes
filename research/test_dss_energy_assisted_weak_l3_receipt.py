import unittest
from fractions import Fraction

from dss_energy_assisted_weak_l3_receipt import verify_bounds


class EnergyAssistedWeakL3ReceiptTests(unittest.TestCase):
    def test_exact_rational_dyadic_bounds(self):
        bounds = verify_bounds()
        self.assertEqual(bounds["C_vel_flux_upper"], Fraction(39, 5))
        self.assertEqual(bounds["sigma_example"], Fraction(3, 4))
        self.assertEqual(bounds["sum_e2_over_tau_factor"], Fraction(4, 1))
        self.assertEqual(bounds["sum_e_factor"], Fraction(5, 2))
        self.assertEqual(bounds["sum_tau_factor"], Fraction(2, 1))


if __name__ == "__main__":
    unittest.main()
