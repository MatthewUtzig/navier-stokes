import unittest
from fractions import Fraction

from research.dss_stability_radius_bridge import derive_threshold


class StabilityRadiusBridgeTests(unittest.TestCase):
    def test_exact_threshold_and_radius(self):
        result = derive_threshold(Fraction(2), Fraction(1), Fraction(3), Fraction(5, 2))
        self.assertEqual(result["epsilon_1"], Fraction(1, 24))
        self.assertEqual(result["epsilon_0"], Fraction(1, 96))
        self.assertEqual(result["radius_squared_threshold"], Fraction(230400))
        self.assertEqual(result["radius_min"], 230400)
        self.assertEqual(result["blowup_lower_constant"], Fraction(1, 2))

    def test_noninteger_radius_uses_exact_ceiling(self):
        result = derive_threshold(Fraction(1), Fraction(1), Fraction(1), Fraction(1, 3))
        self.assertEqual(result["radius_squared_threshold"], Fraction(256, 9))
        self.assertEqual(result["radius_min"], 29)

    def test_profile_lower_bound_controls_threshold(self):
        result = derive_threshold(Fraction(1, 2), Fraction(1, 100), Fraction(1), Fraction(1, 2))
        self.assertEqual(result["epsilon_0"], Fraction(1, 200))
        self.assertLessEqual(result["cutoff_error_squared_upper"], result["target_error_squared"])

    def test_nonlinear_constant_controls_threshold(self):
        result = derive_threshold(Fraction(10), Fraction(100), Fraction(100), Fraction(1))
        self.assertEqual(result["epsilon_0"], Fraction(1, 80000))

    def test_nonpositive_constants_are_rejected(self):
        for values in (
            (0, 1, 1, 1),
            (1, -1, 1, 1),
            (1, 1, 0, 1),
            (1, 1, 1, Fraction(-1, 2)),
        ):
            with self.subTest(values=values):
                with self.assertRaises(ValueError):
                    derive_threshold(*values)

    def test_boolean_and_float_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            derive_threshold(True, 1, 1, 1)
        with self.assertRaises(ValueError):
            derive_threshold(0.5, 1, 1, 1)


if __name__ == "__main__":
    unittest.main()
