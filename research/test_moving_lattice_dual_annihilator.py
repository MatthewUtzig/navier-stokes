import unittest
from fractions import Fraction as F

from check_moving_lattice_dual_annihilator import (
    check_pell_small_periods,
    check_rational_rotation_scale,
    check_scalar_rational_resonance,
    dual_resonance,
    rational_resonance_classes,
    transpose_times_vector,
)


class MovingLatticeDualAnnihilatorTests(unittest.TestCase):
    def setUp(self):
        self.matrix = (
            (F(0), F(-3, 2), F(0)),
            (F(3, 2), F(0), F(0)),
            (F(0), F(0), F(3, 2)),
        )

    def test_transpose_action(self):
        self.assertEqual(
            transpose_times_vector(self.matrix, (2, 0, 0)),
            (F(0), F(-3), F(0)),
        )

    def test_rational_rotation_scale_resonance(self):
        check_rational_rotation_scale()
        self.assertTrue(dual_resonance(self.matrix, (2, 0, 0)))
        self.assertFalse(dual_resonance(self.matrix, (1, 0, 0)))

    def test_rational_scalar_resonance(self):
        check_scalar_rational_resonance()

    def test_exact_residue_class_kernel(self):
        q, residues = rational_resonance_classes(self.matrix)
        self.assertEqual(q, 2)
        self.assertEqual(residues, ((0, 0, 0),))

    def test_pell_periods_tend_to_zero(self):
        check_pell_small_periods(count=24)


if __name__ == "__main__":
    unittest.main()
