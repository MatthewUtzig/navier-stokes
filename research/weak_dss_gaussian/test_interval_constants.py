import unittest
from fractions import Fraction

from interval_constants import (
    arctan_reciprocal_bounds,
    interval_div_positive,
    pi_bounds,
    twisted_frequency_bounds,
)


class RationalConstantEnclosureTests(unittest.TestCase):
    def test_arctan_bounds_contain_reference_values(self):
        lower, upper = arctan_reciprocal_bounds(5, 20)
        reference = Fraction("0.1973955598498807583700497651947902934476")
        self.assertLess(lower, reference)
        self.assertLess(reference, upper)

    def test_machin_pi_bounds_contain_high_precision_decimal(self):
        lower, upper = pi_bounds(20)
        reference = Fraction("3.1415926535897932384626433832795028841971")
        self.assertLess(lower, reference)
        self.assertLess(reference, upper)
        self.assertLess(upper - lower, Fraction(1, 10**20))

    def test_twisted_frequency_interval_contains_exact_reference(self):
        lower, upper = twisted_frequency_bounds(
            ell=1,
            j=1,
            alpha_bounds=(Fraction(1, 4), Fraction(1, 4)),
            period_bounds=(Fraction(2), Fraction(2)),
            pi_term_count=20,
        )
        reference = Fraction("3.0165926535897932384626433832795028841971")
        self.assertLess(lower, reference)
        self.assertLess(reference, upper)

    def test_frequency_handles_negative_mode_index(self):
        lower, upper = twisted_frequency_bounds(
            ell=0, j=-1,
            alpha_bounds=(Fraction(0), Fraction(0)),
            period_bounds=(Fraction(1), Fraction(1)),
            pi_term_count=16,
        )
        pi_lo, pi_hi = pi_bounds(16)
        self.assertEqual((lower, upper), (-2 * pi_hi, -2 * pi_lo))

    def test_nonpositive_period_is_rejected(self):
        with self.assertRaises(ValueError):
            twisted_frequency_bounds(0, 1, (0, 0), (0, 1))

    def test_division_requires_positive_denominator(self):
        with self.assertRaises(ValueError):
            interval_div_positive((Fraction(1), Fraction(2)), (Fraction(0), Fraction(1)))


if __name__ == "__main__":
    unittest.main()
