import unittest
from fractions import Fraction as F

from check_dss_log_periodic_pressure_hodge_bound import (
    check_manufactured_example_norm_ratio,
    check_nonzero_fourier_multiplier,
    multiplier_ratio_squared,
)


class LogPeriodicPressureHodgeBoundTests(unittest.TestCase):
    def test_zero_frequency_is_excluded_from_multiplier_bound(self):
        self.assertEqual(multiplier_ratio_squared(F(0)), F(1))

    def test_nonzero_fourier_multiplier(self):
        check_nonzero_fourier_multiplier()

    def test_manufactured_example_norm_ratio(self):
        check_manufactured_example_norm_ratio()


if __name__ == "__main__":
    unittest.main()
