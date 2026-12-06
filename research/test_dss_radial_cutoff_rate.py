import unittest
from fractions import Fraction

from dss_radial_cutoff_rate import (
    radial_energy_enclosure_pi,
    rotation_tail_coefficient_pi,
)


class DSSRadialCutoffRateTests(unittest.TestCase):
    def test_rotation_tail_coefficient_is_exactly_eight_pi(self):
        self.assertEqual(rotation_tail_coefficient_pi(), Fraction(8))
        self.assertEqual(
            rotation_tail_coefficient_pi(Fraction(9, 4)),
            Fraction(18),
        )

    def test_explicit_enclosure_has_exact_rational_gap(self):
        for radius in (Fraction(2), Fraction(4), Fraction(10), Fraction(100)):
            lower, upper = radial_energy_enclosure_pi(radius)
            self.assertLess(lower, upper)
            self.assertEqual(upper - lower, Fraction(80, 9) / radius**3)

    def test_radius_two_lower_bound(self):
        lower, upper = radial_energy_enclosure_pi(Fraction(2))
        self.assertEqual(lower, Fraction(26, 9))
        self.assertEqual(upper, Fraction(4))

    def test_enclosure_scales_linearly_in_tail_amplitude(self):
        lower_1, upper_1 = radial_energy_enclosure_pi(Fraction(5), Fraction(1))
        lower_4, upper_4 = radial_energy_enclosure_pi(Fraction(5), Fraction(4))
        self.assertEqual(lower_4, 4 * lower_1)
        self.assertEqual(upper_4, 4 * upper_1)

    def test_invalid_radius_and_negative_amplitude_are_rejected(self):
        with self.assertRaises(ValueError):
            radial_energy_enclosure_pi(Fraction(0))
        with self.assertRaises(ValueError):
            rotation_tail_coefficient_pi(Fraction(-1))


if __name__ == "__main__":
    unittest.main()
