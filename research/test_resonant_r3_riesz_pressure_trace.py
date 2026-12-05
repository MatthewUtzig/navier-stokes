import unittest
from fractions import Fraction as F

from check_resonant_r3_riesz_pressure_trace import (
    geometric_trace_error_factor,
    is_radially_l1,
    middle_riesz_decay_exponent,
    near_riesz_power,
    pressure_trace_error_power,
    scaled_trace_increment_power,
    stress_gradient_decay_exponent,
    stress_remainder_decay_exponent,
)


class RieszPressureTraceTests(unittest.TestCase):
    def test_velocity_tail_gives_integrable_stress_remainder(self):
        alpha = stress_remainder_decay_exponent(1, 3)
        self.assertEqual(alpha, 4)
        self.assertTrue(is_radially_l1(alpha, 3))

    def test_crude_gradient_remainder_bound(self):
        self.assertEqual(stress_gradient_decay_exponent(1, 2), 3)

    def test_near_singular_integral_is_r_minus_four(self):
        self.assertEqual(near_riesz_power(3, 3, 1), -4)

    def test_middle_annulus_is_absorbed_by_r_minus_three(self):
        self.assertEqual(middle_riesz_decay_exponent(4), 3)

    def test_discrete_scaling_error_is_summable(self):
        self.assertEqual(geometric_trace_error_factor(2), F(2))
        self.assertEqual(geometric_trace_error_factor(3), F(3, 2))
        self.assertEqual(geometric_trace_error_factor(5), F(5, 4))
        with self.assertRaises(ValueError):
            geometric_trace_error_factor(1)

    def test_pressure_trace_remainder_is_r_minus_three(self):
        scaled = scaled_trace_increment_power(pressure_decay=3, scale_power=2)
        self.assertEqual(scaled, 1)
        self.assertEqual(pressure_trace_error_power(scaled, 2), 3)


if __name__ == "__main__":
    unittest.main()
