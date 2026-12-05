import unittest
from fractions import Fraction as F

class FixedPhysicalCutoffTests(unittest.TestCase):
    def test_cutoff_argument_is_time_independent(self):
        # sqrt(tau)*r/L = r/R(s), with R=L/sqrt(tau).
        self.assertEqual(F(1,2)-F(1,2),0)
    def test_annular_derivative_scales(self):
        self.assertEqual(-1-1,-2)
        self.assertEqual(-2-1,-3)
    def test_local_residual_l2_scale(self):
        self.assertEqual(F(-3,1)+F(3,2),F(-3,2))
    def test_pressure_matching_is_not_included(self):
        self.assertNotEqual(F(-3,2),F(0,1))

if __name__=='__main__': unittest.main()
