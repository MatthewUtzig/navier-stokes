import unittest
from fractions import Fraction

from check_dss_weighted_tail_lorentz import (
    far_pressure_flux_period_sup_upper,
    far_pressure_flux_upper,
    lorentz_combined_constant_upper,
    lorentz_tail_integral_upper,
    lorentz_tail_period_sup_upper,
    lorentz_weight_constant_upper,
)


class DSSWeightedTailLorentzTests(unittest.TestCase):
    def test_weight_lorentz_constant_upper(self):
        self.assertEqual(lorentz_weight_constant_upper(1), Fraction(429, 1120))
        self.assertEqual(lorentz_weight_constant_upper(2), Fraction(429, 4480))

    def test_combined_lorentz_constant_is_below_three_quarters(self):
        combined = lorentz_combined_constant_upper(1)
        self.assertEqual(combined, Fraction(1001, 1400))
        self.assertLess(combined, Fraction(3, 4))

    def test_weighted_tail_integral_upper(self):
        result = lorentz_tail_integral_upper(
            radius=2,
            error_lorentz_time_integral_upper=Fraction(3, 5),
            velocity_weak_l3_sup=2,
            profile_weak_l3_sup=1,
        )
        self.assertEqual(result, Fraction(27, 80))

    def test_weighted_tail_scales_like_radius_minus_two(self):
        args = dict(
            error_lorentz_time_integral_upper=Fraction(3, 5),
            velocity_weak_l3_sup=2,
            profile_weak_l3_sup=1,
        )
        r2 = lorentz_tail_integral_upper(radius=2, **args)
        r4 = lorentz_tail_integral_upper(radius=4, **args)
        self.assertEqual(r2, 4 * r4)

    def test_period_sup_receipt(self):
        result = lorentz_tail_period_sup_upper(
            radius=2,
            period=3,
            error_lorentz_sup=Fraction(1, 2),
            velocity_weak_l3_sup=2,
            profile_weak_l3_sup=1,
        )
        self.assertEqual(result, Fraction(27, 32))

    def test_far_pressure_flux_constant_is_96_R(self):
        tail = Fraction(27, 80)
        result = far_pressure_flux_upper(
            radius=2,
            local_l6_error_sup=Fraction(1, 10),
            tail_upper=tail,
        )
        self.assertEqual(result, Fraction(864, 25))
        expected = 96 * 2 * Fraction(1, 10) * Fraction(3, 5) * 3
        self.assertEqual(result, expected)

    def test_combined_period_flux(self):
        result = far_pressure_flux_period_sup_upper(
            radius=2,
            local_l6_error_sup=Fraction(1, 10),
            period=3,
            error_lorentz_sup=Fraction(1, 2),
            velocity_weak_l3_sup=2,
            profile_weak_l3_sup=1,
        )
        self.assertEqual(result, Fraction(432, 5))

    def test_zero_error_gives_zero_tail(self):
        result = lorentz_tail_integral_upper(
            radius=1, error_lorentz_time_integral_upper=0,
            velocity_weak_l3_sup=2, profile_weak_l3_sup=1,
        )
        self.assertEqual(result, 0)

    def test_invalid_radius_and_float_inputs_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "radius"):
            lorentz_weight_constant_upper(True)
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            lorentz_tail_integral_upper(
                radius=1, error_lorentz_time_integral_upper=1.0,
                velocity_weak_l3_sup=2, profile_weak_l3_sup=1,
            )


if __name__ == "__main__":
    unittest.main()
