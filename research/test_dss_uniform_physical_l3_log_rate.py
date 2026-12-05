from fractions import Fraction
import unittest

from check_dss_uniform_physical_l3_log_rate import (
    critical_l3_scaling_exponent,
    error_decay_exponent,
    local_holder_radius_exponent,
    minimal_onset,
    sufficient_onset_holds,
)


class UniformPhysicalL3LogRateTests(unittest.TestCase):
    def test_critical_l3_scaling_is_invariant(self):
        self.assertEqual(critical_l3_scaling_exponent(), Fraction(0))

    def test_local_holder_loss_is_square_root_of_radius(self):
        self.assertEqual(local_holder_radius_exponent(), Fraction(1, 2))

    def test_radius_rate_equal_to_stability_rate_leaves_decay(self):
        for lam in (Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(3, 2)):
            self.assertEqual(error_decay_exponent(lam, lam), lam / 2)
            self.assertGreater(error_decay_exponent(lam, lam), 0)

    def test_rational_onset_boundary_is_exact(self):
        self.assertFalse(sufficient_onset_holds(1, Fraction(1), Fraction(1), Fraction(1)))
        self.assertTrue(sufficient_onset_holds(2, Fraction(1), Fraction(1), Fraction(1)))
        self.assertEqual(minimal_onset(Fraction(1), Fraction(1), Fraction(1)), 2)

    def test_onset_respects_stability_start(self):
        onset = minimal_onset(Fraction(1), Fraction(1), Fraction(1), Fraction(5, 2))
        self.assertGreaterEqual(onset, 3)
        self.assertTrue(sufficient_onset_holds(onset, Fraction(1), Fraction(1), Fraction(1)))

    def test_larger_radius_rate_improves_constant_but_delays_onset(self):
        baseline = minimal_onset(Fraction(1), Fraction(1), Fraction(1), Fraction(1))
        faster_radius = Fraction(3, 2)
        self.assertEqual(error_decay_exponent(Fraction(1), faster_radius), Fraction(1, 4))
        improved = minimal_onset(
            Fraction(1), Fraction(1), Fraction(1), Fraction(1), radius_rate=faster_radius
        )
        self.assertEqual(baseline, 2)
        self.assertEqual(improved, 3)
        self.assertGreater(faster_radius, Fraction(1))

    def test_invalid_radius_rate_is_rejected(self):
        with self.assertRaises(ValueError):
            minimal_onset(
                Fraction(1), Fraction(1), Fraction(1), Fraction(1), radius_rate=Fraction(2)
            )

    def test_favorable_bounds_do_not_increase_onset(self):
        base = minimal_onset(Fraction(3), Fraction(1, 2), Fraction(1, 4), Fraction(2))
        self.assertLessEqual(
            minimal_onset(Fraction(3), Fraction(1), Fraction(1, 4), Fraction(2)),
            base,
        )
        self.assertLessEqual(
            minimal_onset(Fraction(3), Fraction(1, 2), Fraction(1, 2), Fraction(2)),
            base,
        )
        self.assertLessEqual(
            minimal_onset(Fraction(2), Fraction(1, 2), Fraction(1, 4), Fraction(2)),
            base,
        )

    def test_invalid_enclosures_are_rejected(self):
        with self.assertRaises(ValueError):
            minimal_onset(Fraction(1), Fraction(0), Fraction(1))
        with self.assertRaises(ValueError):
            minimal_onset(Fraction(1), Fraction(1), Fraction(0))


if __name__ == "__main__":
    unittest.main()
