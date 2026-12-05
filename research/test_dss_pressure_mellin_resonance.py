import unittest
from fractions import Fraction as F

from check_dss_pressure_mellin_resonance import (
    check_core_decay,
    check_degree_one_nonzero_modes,
    check_factorization,
    check_nonresonant_filter,
    check_unique_resonance,
    resolvent_multiplier,
    symbol,
)


class PressureMellinResonanceTests(unittest.TestCase):
    def test_operator_factorization(self):
        self.assertTrue(check_factorization())

    def test_only_degree_one_zero_mode_is_resonant(self):
        self.assertTrue(check_unique_resonance())

    def test_higher_harmonics_have_unique_periodic_filter(self):
        self.assertTrue(check_nonresonant_filter())

    def test_degree_one_nonzero_floquet_modes_are_nonresonant(self):
        self.assertTrue(check_degree_one_nonzero_modes())

    def test_degree_zero_has_no_periodic_symbol_kernel(self):
        self.assertNotEqual(symbol(0, F(0)), (F(0), F(0)))
        self.assertEqual(
            resolvent_multiplier(0, F(0)),
            (F(1, 2), F(0)),
        )

    def test_core_multipoles_decay_only_from_degree_two_up(self):
        self.assertTrue(check_core_decay())


if __name__ == "__main__":
    unittest.main()
