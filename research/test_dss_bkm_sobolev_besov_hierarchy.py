"""Regression tests for the DSS-to-BKM Sobolev/Besov hierarchy."""
from fractions import Fraction as F
import unittest

from check_dss_bkm_sobolev_besov_hierarchy import (
    besov_endpoint_floor,
    check_endpoint_limit_algebra,
    check_grid,
    check_special_cases,
    sobolev_exponents,
)


class DssBkmSobolevBesovTests(unittest.TestCase):
    def test_full_rational_grid(self):
        self.assertEqual(check_grid(), 1000)

    def test_known_exponents(self):
        theta, inverse, energy, time = sobolev_exponents(F(8, 3))
        self.assertEqual((theta, inverse, energy, time),
                         (F(9, 10), F(10, 9), F(1, 18), F(19, 18)))

    def test_endpoint_and_special_cases(self):
        check_special_cases()
        check_endpoint_limit_algebra()

    def test_besov_endpoint(self):
        self.assertEqual(besov_endpoint_floor(F(3, 5), F(2), F(3, 1000)), F(100))

    def test_rejects_non_embedding_sobolev_range(self):
        for s in (F(2), F(5, 2), F(12, 5)):
            with self.assertRaises(ValueError):
                sobolev_exponents(s)

    def test_rejects_invalid_besov_inputs(self):
        with self.assertRaises(ValueError):
            besov_endpoint_floor(F(0), F(1), F(1))
        with self.assertRaises(ValueError):
            besov_endpoint_floor(F(1), F(0), F(1))
        with self.assertRaises(ValueError):
            besov_endpoint_floor(F(1), F(1), F(0))


if __name__ == "__main__":
    unittest.main()
