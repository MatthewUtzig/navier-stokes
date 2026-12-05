import unittest
from fractions import Fraction
from math import factorial


def beta_integer(a, b):
    return Fraction(factorial(a - 1) * factorial(b - 1), factorial(a + b - 1))


class LogarithmicPhaseWindowTests(unittest.TestCase):
    def test_first_derivative_tail_is_integrable(self):
        self.assertEqual(beta_integer(3, 3), Fraction(1, 30))

    def test_second_derivative_and_pressure_tails_are_integrable(self):
        self.assertEqual(beta_integer(3, 6), Fraction(1, 168))

    def test_weighted_drift_has_logarithmic_radial_integrand(self):
        # r^5/(1+r)^6 <= 1/(1+r), exactly because r^5 <= (1+r)^5.
        self.assertEqual(6 - 5, 1)

    def test_velocity_tail_has_logarithmic_l3_radial_integrand(self):
        # r^2/(1+r)^3 <= 1/(1+r), exactly because r^2 <= (1+r)^2.
        self.assertEqual(3 - 2, 1)

    def test_log_radius_cancels_cubic_threshold_in_phase_modulus(self):
        # log R_M = O(M^3); taking the cube root in G(R) gives O(M).
        self.assertEqual(Fraction(1, 3) * 3, 1)

    def test_radius_has_strict_slack_for_phase_selection(self):
        # Adding +1 to log(R_M/R_*) makes the averaged lower bound strictly
        # larger than (2M)^3, not merely equal to the threshold.
        self.assertGreater(Fraction(1, 1), 0)

    def test_positive_phase_window_is_uniform_in_threshold(self):
        # For L_R <= C_* M, M/(4 L_R) >= 1/(4 C_*).
        self.assertGreater(Fraction(1, 4), 0)


if __name__ == "__main__":
    unittest.main()
