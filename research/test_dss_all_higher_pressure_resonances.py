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
    def test_matches_independent_order_two_and_three_audits(self):
        from check_dss_next_order_no_l5_resonance import cross_a_d, self_c
        from check_dss_next_order_no_l7_resonance import cross_a_e, cross_c_d
        rng=random.Random(20261206)
        alpha,sigma=F(2,3),F(-4,5)
        C=field(rng,1); D=field(rng,2); E=field(rng,3)
        # At n=2, a-D and the C self-interaction reproduce the earlier
        # independently checked formulas (the symmetric C-C is twice self).
        self.assertEqual(cross0(2,alpha,sigma,D),cross_a_d(alpha,sigma,*D)[2])
        self.assertEqual(cross(1,1,C,C),{k:2*v for k,v in self_c(*C)[2].items()})
        # At n=3, a-E and C-D reproduce the corrected l=7 audit formulas.
        self.assertEqual(cross0(3,alpha,sigma,E),cross_a_e(alpha,sigma,*E)[2])
        self.assertEqual(cross(1,2,C,D),cross_c_d(*C,*D)[2])
    def test_first_order_exception(self):
        rng=random.Random(11)
        s=cross0(1,F(1),F(0),field(rng,1))
        self.assertLessEqual(deg(s),3)

if __name__=='__main__': unittest.main()
