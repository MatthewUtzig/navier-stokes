import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from heat_kernel_endpoint import (
    absolute_time_integrable,
    endpoint_shell_mass,
    heat_derivative_exponent,
)


class HeatKernelEndpointTests(unittest.TestCase):
    def test_scale_matched_pair_is_logarithmic_in_every_dimension(self):
        for d in range(2, 65):
            self.assertEqual(heat_derivative_exponent(d, F(d, 2), F(d)), 1)
            self.assertFalse(absolute_time_integrable(heat_derivative_exponent(
                d, F(d, 2), F(d)
            )))
            self.assertEqual(endpoint_shell_mass(1), "constant")

    def test_integrability_criterion_matches_reciprocal_gap(self):
        for d in range(2, 33):
            p = F(d, 2)
            for q in (F(d, 1), F(2 * d, 3), F(2 * d, 1)):
                gamma = heat_derivative_exponent(d, p, q)
                self.assertEqual(absolute_time_integrable(gamma),
                                 F(1, p) - F(1, q) < F(1, d))

    def test_five_dimensional_axisymmetric_bridge_is_endpoint(self):
        gamma = heat_derivative_exponent(5, F(5, 2), F(5))
        self.assertEqual(gamma, F(1))
        self.assertEqual(endpoint_shell_mass(gamma), "constant")

    def test_positive_temporal_gain_repairs_scalar_kernel_only(self):
        gamma = F(1)
        for alpha in (F(1, 100), F(1, 8), F(1, 2)):
            improved = gamma - alpha
            self.assertTrue(absolute_time_integrable(improved))
            self.assertEqual(endpoint_shell_mass(improved), "summable")

    def test_subcritical_and_supercritical_shell_classification(self):
        self.assertEqual(endpoint_shell_mass(F(7, 8)), "summable")
        self.assertEqual(endpoint_shell_mass(F(13, 12)), "growing")
        self.assertTrue(absolute_time_integrable(F(7, 8)))
        self.assertFalse(absolute_time_integrable(F(13, 12)))

    def test_invalid_exponents_rejected(self):
        with self.assertRaises(ValueError):
            heat_derivative_exponent(0, 2, 3)
        with self.assertRaises(ValueError):
            heat_derivative_exponent(3, 0, 3)
        with self.assertRaises(ValueError):
            heat_derivative_exponent(3, 4, 3)


if __name__ == "__main__":
    unittest.main()
