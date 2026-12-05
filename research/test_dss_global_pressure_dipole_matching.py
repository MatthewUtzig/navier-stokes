import unittest
from fractions import Fraction as F

from check_dss_global_pressure_dipole_matching import (
    check_asymptotic_error,
    check_fourier_modes,
    check_renormalized_moment,
    check_zero_mode,
    mode_pressure,
)


class GlobalPressureDipoleTests(unittest.TestCase):
    def test_fourier_pressure_multiplier_and_local_ode(self):
        self.assertTrue(check_fourier_modes())

    def test_zero_frequency_is_fixed_by_core_moment(self):
        self.assertTrue(check_zero_mode())

    def test_renormalized_moment_is_radius_independent(self):
        self.assertTrue(check_renormalized_moment())

    def test_integrable_asymptotic_error_decays(self):
        self.assertLess(check_asymptotic_error(), 0)

    def test_nonzero_floquet_mode_has_no_local_constant(self):
        h = (F(2, 3), F(1, 5))
        a, K, p, p_simple, ik = mode_pressure(h, F(3, 7), F(3, 11))
        self.assertEqual(p, p_simple)
        self.assertEqual(
            (-(ik[1] * p[1]), ik[1] * p[0]),
            K,
        )

    def test_zero_mode_moment_changes_pressure_only_by_constant(self):
        h = (F(1, 2), F(0))
        moment_a = (F(0), F(0))
        moment_b = (F(3, 4), F(-1, 3))
        *_, p_a, p_a_simple, _ = mode_pressure(h, F(0), F(2, 5), moment_a)
        *_, p_b, p_b_simple, _ = mode_pressure(h, F(0), F(2, 5), moment_b)
        self.assertEqual(p_a, p_a_simple)
        self.assertEqual(p_b, p_b_simple)
        self.assertEqual(
            (p_b[0] - p_a[0], p_b[1] - p_a[1]),
            (F(-1, 4), F(1, 9)),
        )


if __name__ == "__main__":
    unittest.main()
