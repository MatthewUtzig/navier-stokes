import unittest
from fractions import Fraction as F

from check_enstrophy_profile_lower_bound import (
    derivative_sign_factor,
    minimum_value,
    minimizer,
    objective_fourth_power,
    verify,
)


class EnstrophyLowerBoundTests(unittest.TestCase):
    def test_exact_minimizer_for_multiple_viscosities(self):
        for nu in (F(1, 3), F(1), F(5, 2)):
            result = verify(nu)
            self.assertEqual(F(result["x_star"]), F(3, 4) / nu)
            self.assertEqual(F(result["h_min"]), F(64, 27) * nu ** 3)

    def test_derivative_sign_changes_at_minimizer(self):
        nu = F(7, 5)
        x_star = minimizer(nu)
        self.assertLess(derivative_sign_factor(nu, x_star / 2), 0)
        self.assertEqual(derivative_sign_factor(nu, x_star), 0)
        self.assertGreater(derivative_sign_factor(nu, 2 * x_star), 0)

    def test_objective_samples_are_above_minimum(self):
        nu = F(3, 2)
        x_star = minimizer(nu)
        h_min = minimum_value(nu)
        for x in (x_star / 4, x_star / 2, x_star, 2 * x_star, 4 * x_star):
            self.assertGreaterEqual(objective_fourth_power(nu, x), h_min)

    def test_reject_nonpositive_viscosity(self):
        for nu in (F(0), F(-1)):
            with self.assertRaises(ValueError):
                minimizer(nu)

    def test_reject_nonpositive_ratio(self):
        with self.assertRaises(ValueError):
            objective_fourth_power(F(1), F(0))
        with self.assertRaises(ValueError):
            objective_fourth_power(F(1), F(-1))


if __name__ == "__main__":
    unittest.main()
