import unittest
from fractions import Fraction as F

from check_dss_pressure_mellin_h2 import (
    check_all_modes,
    check_degree_one_flux_filter,
    check_mode_bounds,
    check_sharp_cases,
)


class PressureMellinH2Tests(unittest.TestCase):
    def test_uniform_bounds_for_all_higher_harmonics(self):
        self.assertTrue(check_all_modes(max_ell=48))

    def test_selected_mode_bounds(self):
        for ell in (2, 3, 5, 12, 32):
            for x in (F(0), F(1, 100), F(1), F(ell * (ell + 1) - 2), F(1000)):
                self.assertTrue(check_mode_bounds(ell, x))

    def test_sharp_constants_are_attained(self):
        self.assertTrue(check_sharp_cases())

    def test_degree_one_flux_derivative_cancels_resonance(self):
        self.assertTrue(check_degree_one_flux_filter())


if __name__ == "__main__":
    unittest.main()
