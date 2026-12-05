import unittest
from fractions import Fraction

from check_dss_kato_phase_alignment import (
    aligned_window_absolute,
    phase_average_identity,
    phase_window_mass,
    shifted_profile_value,
)


class DSSKatoPhaseAlignmentTests(unittest.TestCase):
    def test_offset_window_fubini_identity_exactly(self):
        values = [1, 0, Fraction(1, 2), 3, 0, 2, Fraction(1, 3)]
        lhs, rhs = phase_average_identity(values, offset=1, length=2)
        self.assertEqual(lhs, rhs)
        self.assertEqual(lhs, 2 * sum(map(Fraction, values), Fraction(0)))

    def test_original_and_offset_windows_are_not_interchangeable(self):
        # All mass lies in [3,4): theta=2 sees zero on [2,3), but one on [3,4).
        values = [0, 0, 0, 1, 0, 0, 0, 0]
        original = phase_window_mass(values, theta=2, offset=0, length=1)
        kato_aligned = phase_window_mass(values, theta=2, offset=1, length=1)
        self.assertEqual(original, 0)
        self.assertEqual(kato_aligned, 1)

    def test_phase_translated_profile_is_the_limit_on_relative_window(self):
        values = [0, 0, 0, 1, 0, 0, 0, 0]
        theta = 2
        h = 1
        shifted = shifted_profile_value(values, theta=theta, relative_time=h)
        unshifted = values[h]
        self.assertEqual(shifted, 1)
        self.assertEqual(unshifted, 0)
        self.assertNotEqual(shifted, unshifted)

    def test_profile_phase_repeats_after_each_dss_period(self):
        values = [0, 2, 0, 1, 0, 3]
        theta, h = 4, 2
        expected = values[(theta + h) % len(values)]
        for n in range(5):
            self.assertEqual(
                shifted_profile_value(values, theta=theta, relative_time=h, period_index=n),
                expected,
            )

    def test_kato_windows_are_aligned_and_disjoint(self):
        period, theta, offset, length = 8, 3, 1, 2
        windows = [
            aligned_window_absolute(
                period, theta=theta, offset=offset,
                length=length, period_index=n,
            )
            for n in range(4)
        ]
        self.assertEqual(windows[0], (4, 6))
        for left, right in zip(windows, windows[1:]):
            self.assertLessEqual(left[1], right[0])

    def test_phase_average_positive_mass_selects_a_positive_window(self):
        values = [0, 0, 0, Fraction(1, 3), 0, 0]
        lhs, rhs = phase_average_identity(values, offset=2, length=1)
        self.assertGreater(lhs, 0)
        masses = [
            phase_window_mass(values, theta=t, offset=2, length=1)
            for t in range(len(values))
        ]
        self.assertTrue(any(m > 0 for m in masses))

    def test_window_longer_than_period_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "cannot exceed"):
            phase_window_mass([1, 2, 3], theta=0, offset=0, length=4)


if __name__ == "__main__":
    unittest.main()
