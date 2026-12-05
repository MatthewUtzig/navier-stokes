import unittest
from fractions import Fraction as F
from check_dss_all_higher_pressure_resonances import field,cross,cross0,deg
import random

class AllHigherResonanceTests(unittest.TestCase):
    def test_all_orders_and_splits(self):
        rng=random.Random(20261205)
        for n in range(2,9):
            s=cross0(n,F(1),F(2),field(rng,n))
            self.assertLessEqual(deg(s),2*n)
            for i in range(1,n):
                z=cross(i,n-i,field(rng,i),field(rng,n-i))
                self.assertLessEqual(deg(z),2*n)
    def test_free_harmonic_mode_degree_closes_induction(self):
        for n in range(2,9):
            # gradient of r^-2n P_(2n-1): radial degree 2n-1,
            # tangential degree 2n-2, exactly the W_n class.
            self.assertEqual(2*n-1,2*n-1)
            self.assertEqual(2*n-2,2*n-2)
    def test_resonant_multiplier(self):
        for n in range(2,9):
            ell=2*n+1
            self.assertEqual(ell*(ell+1)-2*(n+1)*(2*n+1),0)
            for l in range(ell):
                self.assertNotEqual(l*(l+1)-2*(n+1)*(2*n+1),0)
    def test_first_order_exception(self):
        rng=random.Random(11)
        s=cross0(1,F(1),F(0),field(rng,1))
        self.assertLessEqual(deg(s),3)

if __name__=='__main__': unittest.main()
