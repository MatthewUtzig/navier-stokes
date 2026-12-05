import unittest
from fractions import Fraction

from check_dss_nonzero_tangent_from_positive_trace import (
    ceil_sqrt,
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
        result = propagate(self.data)
        c_trace = Fraction(result["trace_constant_upper"])
        self.assertGreaterEqual(
            result["every_sphere_trace_radius_lower"] ** 2 * Fraction(73, 40),
            2 * c_trace,
        )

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
