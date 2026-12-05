import unittest
from fractions import Fraction as F
from check_dss_pressure_multipole_renormalization import radial_integral_power

class MultipoleRenormalizationTests(unittest.TestCase):
    def test_leading_power(self):
        for n in range(2,13): self.assertEqual(radial_integral_power(n,0),2*n-3)
    def test_resonant_order_is_logarithmic(self):
        for n in range(2,13): self.assertEqual(radial_integral_power(n,n-1),-1)
    def test_next_order_is_convergent(self):
        for n in range(2,13): self.assertEqual(radial_integral_power(n,n),-3)
    def test_physical_cutoff_exponent(self):
        for n in range(2,13):
            for k in range(n-1):
                self.assertEqual(F(n-1)-F(2*n-2*k-2,2),k)

if __name__=='__main__': unittest.main()
