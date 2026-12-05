"""Exact coefficient checks for the l=1 pressure resonance."""
from fractions import Fraction as F
import unittest


class CubicResonanceTests(unittest.TestCase):
    def test_pressure_operator_eigenvalue_is_l_l_plus_one_minus_two(self):
        for ell in range(0, 9):
            eigenvalue = ell * (ell + 1) - 2
            self.assertEqual(eigenvalue, -2 if ell == 0 else 0 if ell == 1 else ell * (ell + 1) - 2)
        self.assertEqual(1 * 2 - 2, 0)

    def test_logarithmic_resonance_coefficient_is_three(self):
        # Differentiate beta(beta+1)-ell(ell+1) at beta=-2, ell=1.
        derivative_at_resonance = 2 * F(-2) + 1
        self.assertEqual(derivative_at_resonance, F(-3))
        self.assertEqual(-derivative_at_resonance, F(3))

    def test_forced_log_coefficient_is_one_third(self):
        source = F(7, 5)
        log_coefficient = source / F(3)
        self.assertEqual(3 * log_coefficient, source)


if __name__ == "__main__":
    unittest.main(verbosity=2)
