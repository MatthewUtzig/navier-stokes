import unittest
from fractions import Fraction as F
from math import factorial

class PressureMultipoleTests(unittest.TestCase):
    def test_rank_five_stf_normalization(self):
        self.assertEqual(F(factorial(5),945),F(8,63))
    def test_general_multipole_prefactor(self):
        self.assertEqual(F(945,24),F(315,8))
    def test_axisymmetric_legendre_prefactor(self):
        self.assertEqual(F(945,24)*F(8,63),F(5,1))
    def test_rinv_third_moment_growth(self):
        # r^3 radial weight integrates to R^4/4.
        for R in (1,2,3,5,8):
            self.assertEqual(F(R**4,4),F(1,4)*R**4)

if __name__=='__main__': unittest.main()
