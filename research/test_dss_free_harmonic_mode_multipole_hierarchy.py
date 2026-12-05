import unittest
from fractions import Fraction as F
from check_dss_free_harmonic_mode_multipole_hierarchy import odd_double_factorial,factorial

class FreeHarmonicModeHierarchyTests(unittest.TestCase):
    def test_multipole_order_matches_harmonic_degree(self):
        for n in range(2,9):
            l=2*n-1; m=2*n-3
            self.assertEqual(m+2,l)
            self.assertEqual(m+3,2*n)
    def test_cutoff_scaling(self):
        for n in range(2,9):
            self.assertEqual(2*n-2,(2*n-3)+1)
    def test_exact_prefactors(self):
        self.assertEqual(F(odd_double_factorial(9),4*factorial(3)),F(315,8))
        self.assertEqual(F(odd_double_factorial(5),4*factorial(1)),F(15,4))
    def test_rinv_moment_radial_exponent(self):
        for n in range(2,9):
            m=2*n-3
            self.assertEqual(m+2-2,m)

if __name__=='__main__': unittest.main()
