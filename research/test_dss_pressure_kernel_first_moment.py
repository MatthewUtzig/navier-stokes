import unittest
from fractions import Fraction
from itertools import product

from check_dss_pressure_kernel_first_moment import (
    differentiated_kernel_first_moment,
    sphere_fourth,
    sphere_second,
    verify_all,
)


class TestDifferentiatedRieszKernelMoment(unittest.TestCase):
    def test_second_spherical_moment_is_exact(self):
        for a, b in product(range(3), repeat=2):
            self.assertEqual(sphere_second(a, b), Fraction(int(a == b), 3))

    def test_fourth_spherical_moment_is_exact(self):
        for indices in product(range(3), repeat=4):
            i, j, k, ell = indices
            expected = (
                int(i == j and k == ell)
                + int(i == k and j == ell)
                + int(i == ell and j == k)
            )
            self.assertEqual(sphere_fourth(*indices), Fraction(expected, 15))

    def test_all_81_first_moments_cancel_exactly(self):
        for indices in product(range(3), repeat=4):
            self.assertEqual(
                differentiated_kernel_first_moment(*indices), Fraction(0)
            )
        self.assertEqual(verify_all(), 81)


if __name__ == "__main__":
    unittest.main()
