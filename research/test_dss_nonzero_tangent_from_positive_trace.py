import unittest
from fractions import Fraction

from check_dss_nonzero_tangent_from_positive_trace import (
    propagate,
    self_test,
    sqrt_lower,
    sqrt_upper,
)


class NonzeroTangentFromPositiveTraceTests(unittest.TestCase):
    def setUp(self):
        self.data = {
            "L_lower": "73/40",
            "P_upper": "1",
            "nu_upper": "1",
            "C_G_upper": "1/10",
            "C_R_upper": "1/5",
            "C_W_upper": "1",
        }

    def test_self_test(self):
        result = self_test()
        self.assertGreater(Fraction(result["tangent_L3_mass_lower_per_log_unit"]), 0)

    def test_trace_radius_is_exact_ceiling(self):
        data = dict(self.data, C_G_upper="1/2")
        result = propagate(data)
        c_trace = Fraction(result["trace_constant_upper"])
        l0 = Fraction(data["L_lower"])
        radius = result["every_sphere_trace_radius_lower"]
        self.assertEqual(c_trace, Fraction(33, 10))
        self.assertEqual(radius, 2)
        self.assertLess((radius - 1) ** 2 * l0, 2 * c_trace)
        self.assertGreaterEqual(radius ** 2 * l0, 2 * c_trace)

    def test_phase_lower_bounds_are_conservative(self):
        data = dict(self.data, P_upper="3/2", C_W_upper="5/4")
        result = propagate(data)
        l0 = Fraction(data["L_lower"])
        period = Fraction(data["P_upper"])
        amplitude = Fraction(data["C_W_upper"])
        cubic_mass = Fraction(result["tangent_L3_mass_lower_per_log_unit"])
        profile = Fraction(result["profile_bad_phase_measure_lower"])
        physical = Fraction(result["physical_bad_phase_measure_lower"])
        self.assertGreater(cubic_mass, 0)
        self.assertLessEqual(704 * period * cubic_mass ** 2, 7 * l0 ** 3)
        self.assertEqual(profile, Fraction(7, 704) * cubic_mass / amplitude ** 3)
        self.assertEqual(physical, profile / 2)
        self.assertFalse(result["input_bounds_independently_validated"])
        self.assertFalse(result["profile_existence_verified"])
        self.assertFalse(result["PDE_or_blowup_verified"])

    def test_square_root_bounds_are_outward(self):
        x = Fraction(17, 23)
        self.assertLessEqual(sqrt_lower(x) ** 2, x)
        self.assertGreaterEqual(sqrt_upper(x) ** 2, x)

    def test_invalid_zero_L_is_rejected(self):
        data = dict(self.data, L_lower="0")
        with self.assertRaises(RuntimeError):
            propagate(data)

    def test_negative_tail_constant_is_rejected(self):
        data = dict(self.data, C_W_upper="-1")
        with self.assertRaises(RuntimeError):
            propagate(data)

    def test_malformed_rational_is_rejected(self):
        data = dict(self.data, P_upper="1/0")
        with self.assertRaises(ValueError):
            propagate(data)

    def test_float_input_is_rejected(self):
        data = dict(self.data, L_lower=1.0)
        with self.assertRaises(ValueError):
            propagate(data)


if __name__ == "__main__":
    unittest.main()
