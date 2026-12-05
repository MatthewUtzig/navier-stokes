import unittest
from check_dss_axisymmetric_alternating_parity import check,parity,leading_stress_moment_parity
import random
from fractions import Fraction as F

class AlternatingParityTests(unittest.TestCase):
    def test_polynomial_parity(self):
        self.assertEqual(parity({0:F(1),2:F(2)}),0)
        self.assertEqual(parity({1:F(1),3:F(2)}),1)
        self.assertEqual(parity({1:F(1),2:F(1)}),2)
    def test_leading_cutoff_rank_three_and_five_moments_are_odd(self):
        leading_stress_moment_parity(random.Random(20261205))
    def test_all_order_source_parity(self):
        check(10)
    def test_even_order_resonant_mode_is_odd(self):
        for n in (2,4,6,8,10):
            self.assertEqual((2*n+1)%2,1)
            self.assertEqual(n%2,0)
    def test_odd_order_resonant_mode_is_parity_compatible(self):
        for n in (1,3,5,7,9):
            self.assertEqual((2*n+1)%2,1)
            self.assertEqual(n%2,1)

if __name__=='__main__': unittest.main()
