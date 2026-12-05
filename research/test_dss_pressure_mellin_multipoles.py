import unittest
from fractions import Fraction as F

from check_dss_pressure_mellin_multipoles import (
    check_core_multipole_decay,
    check_degree_one_nonzero_modes,
    check_degree_zero_local_resolvent,
    check_degree_zero_monopole_l3_obstruction,
    check_higher_harmonic_filters,
    monopole_l3_log_coefficient,
    periodic_filter_multiplier,
    resolvent_multiplier,
)


class PressureMellinMultipoleTests(unittest.TestCase):
    def test_higher_harmonics_have_unique_two_sided_filters(self):
        self.assertTrue(check_higher_harmonic_filters())

    def test_degree_one_nonzero_modes_use_the_nonresonant_filter(self):
        self.assertTrue(check_degree_one_nonzero_modes())

    def test_degree_one_zero_mode_requires_renormalized_moment(self):
        with self.assertRaises(ZeroDivisionError):
            periodic_filter_multiplier(1, F(0))

    def test_degree_zero_local_symbol_is_invertible(self):
        self.assertTrue(check_degree_zero_local_resolvent())
        self.assertEqual(resolvent_multiplier(0, F(0)), (F(1, 2), F(0)))

    def test_higher_core_multipoles_decay_faster_than_dipole(self):
        self.assertTrue(check_core_multipole_decay())

    def test_nonzero_degree_zero_monopole_is_not_global_l3_pressure(self):
        self.assertTrue(check_degree_zero_monopole_l3_obstruction())
        self.assertEqual(monopole_l3_log_coefficient(F(0)), F(0))
        self.assertGreater(monopole_l3_log_coefficient(F(3, 5)), F(0))


if __name__ == "__main__":
    unittest.main()
