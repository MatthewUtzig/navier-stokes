"""Regression tests for formal radial-profile WKB mode balances."""
import unittest
from fractions import Fraction as Q

from verify_radial_profile_wkb_mode_balance import mode_data, verify


class RadialProfileWKBModeBalanceTests(unittest.TestCase):
    def test_reference_parameters(self):
        data = mode_data(Q(1), Q(4), Q(4))
        self.assertEqual(data["p"], Q(13, 4))
        self.assertEqual(data["b"], Q(117, 32))
        self.assertEqual(data["c_squared"], Q(3, 2))
        self.assertEqual(data["stretched_power"], Q(-1, 2))
        self.assertEqual(data["fast_rate"], Q(2))
        self.assertEqual(data["fast_power"], Q(-1, 4))
        self.assertTrue(all(v == 0 for v in data["residuals"].values()))

    def test_exact_rational_parameter_grid(self):
        lambdas = (Q(1, 2), Q(1), Q(3, 2), Q(2))
        scales = (Q(1, 3), Q(2), Q(7))
        cores = (Q(1, 2), Q(4, 3), Q(5))
        for lam in lambdas:
            for scale in scales:
                for h in cores:
                    with self.subTest(lam=lam, scale=scale, h=h):
                        self.assertTrue(verify(lam, scale, h))

    def test_positive_parameters_give_p_above_two(self):
        for lam in (Q(1, 5), Q(1), Q(4)):
            for h in (Q(1, 7), Q(1), Q(9)):
                self.assertGreater(mode_data(lam, Q(2), h)["p"], 2)

    def test_nonpositive_parameters_are_rejected(self):
        for params in ((Q(0), Q(1), Q(1)),
                       (Q(1), Q(0), Q(1)),
                       (Q(1), Q(1), Q(0)),
                       (Q(-1), Q(1), Q(1))):
            with self.subTest(params=params):
                with self.assertRaises(ValueError):
                    mode_data(*params)


if __name__ == "__main__":
    unittest.main()
