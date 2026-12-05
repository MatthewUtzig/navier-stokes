#!/usr/bin/env python3
"""Synthetic exact-rational tests for swirl-dependent DSS resonance."""
from fractions import Fraction as F
import unittest

from check_axisymmetric_swirl_pressure_resonance import check_parameters


class SwirlPressureResonanceTests(unittest.TestCase):
    def test_no_swirl_reproduces_existing_coefficient(self):
        result = check_parameters(F(1), F(1), F(0), F(0))
        self.assertEqual(result["source_l3"], -F(93, 10))
        self.assertEqual(result["L3"], -F(93, 70))

    def test_tuned_swirl_cancels_first_resonance(self):
        alpha = F(2)
        tau = F(31, 60) * alpha**2
        result = check_parameters(F(1), alpha, tau, F(7, 9))
        self.assertEqual(result["source_l3"], 0)
        self.assertEqual(result["L3"], 0)

    def test_swirl_below_threshold_keeps_negative_sign(self):
        result = check_parameters(F(1), F(1), F(1, 4), F(0))
        self.assertLess(result["L3"], 0)

    def test_swirl_above_threshold_reverses_sign(self):
        result = check_parameters(F(1), F(1), F(1), F(0))
        self.assertEqual(result["source_l3"], F(87, 10))
        self.assertEqual(result["L3"], F(87, 70))

    def test_threshold_only_cancels_l3_not_the_entire_source(self):
        result = check_parameters(F(1), F(1), F(31, 60), F(0))
        self.assertEqual(result["source_l3"], 0)
        self.assertTrue(any(result["source"].get(k, F(0)) != 0 for k in (0, 1, 2)))

    def test_viscosity_does_not_change_resonant_coefficient(self):
        values = [
            check_parameters(nu, F(3, 2), F(2, 5), F(1, 7))["L3"]
            for nu in (F(1, 10), F(1, 3), F(1), F(7, 2), F(20))
        ]
        self.assertTrue(all(value == values[0] for value in values))

    def test_pressure_dipole_does_not_change_resonant_coefficient(self):
        values = [
            check_parameters(F(1), F(2), F(1, 3), beta)["L3"]
            for beta in (F(-5), F(-1), F(0), F(1, 3), F(9))
        ]
        self.assertTrue(all(value == values[0] for value in values))

    def test_pressure_dipole_only_changes_c_squared_source_term(self):
        a = check_parameters(F(1), F(1), F(1, 4), F(0))["source"]
        b = check_parameters(F(1), F(1), F(1, 4), F(2))["source"]
        self.assertEqual(set(a) | set(b), {0, 1, 2, 3})
        self.assertEqual(b[2] - a[2], -36)
        for degree in (0, 1, 3):
            self.assertEqual(a.get(degree, F(0)), b.get(degree, F(0)))

    def test_viscosity_only_changes_constant_and_quadratic_terms(self):
        a = check_parameters(F(1), F(1), F(1, 4), F(0))["source"]
        b = check_parameters(F(3), F(1), F(1, 4), F(0))["source"]
        self.assertEqual(a[1], b[1])
        self.assertEqual(a[3], b[3])
        self.assertNotEqual(a[0], b[0])
        self.assertNotEqual(a[2], b[2])

    def test_full_source_polynomial(self):
        result = check_parameters(F(1), F(1), F(1, 4), F(2, 3))
        self.assertEqual(result["source"], {
            0: F(4), 1: F(4), 3: F(-12)
        })
        self.assertEqual(result["source_l3"], -F(24, 5))

    def test_pure_swirl_has_no_degree_three_projection(self):
        result = check_parameters(F(2), F(0), F(3), F(5, 7))
        self.assertEqual(result["source_l3"], 0)
        self.assertEqual(result["L3"], 0)

    def test_negative_swirl_square_is_rejected(self):
        with self.assertRaises(ValueError):
            check_parameters(F(1), F(1), F(-1, 10), F(0))

    def test_float_input_is_rejected(self):
        with self.assertRaises(TypeError):
            check_parameters(1.0, F(1), F(0), F(0))

    def test_boolean_input_is_rejected(self):
        with self.assertRaises(TypeError):
            check_parameters(F(1), True, F(0), F(0))

    def test_log_coefficient_is_exact(self):
        for alpha in (F(-3), F(-1), F(1), F(4)):
            for tau in (F(0), F(31, 60) * alpha**2, 2 * alpha**2):
                result = check_parameters(F(2), alpha, tau, F(-2, 5))
                self.assertEqual(
                    result["L3"],
                    F(3, 70) * alpha * (60 * tau - 31 * alpha**2),
                )

    def test_resonant_coefficient_is_odd_in_meridional_amplitude(self):
        pos = check_parameters(F(1), F(2), F(1, 3), F(0))["L3"]
        neg = check_parameters(F(1), F(-2), F(1, 3), F(0))["L3"]
        self.assertEqual(neg, -pos)

    def test_parameter_grid_preserves_all_identities(self):
        cases = 0
        for alpha in (F(-2), F(-1), F(1), F(2)):
            for tau in (F(0), F(31, 60) * alpha**2, 2 * alpha**2):
                for nu in (F(1, 3), F(2)):
                    for beta in (F(-1), F(0), F(1, 2)):
                        check_parameters(nu, alpha, tau, beta)
                        cases += 1
        self.assertEqual(cases, 72)


if __name__ == "__main__":
    unittest.main()
