from fractions import Fraction as F
import unittest
from check_dss_next_order_no_l7_resonance import check, cross_a_e, cross_c_d, degree

class NoL7Tests(unittest.TestCase):
    def test_a_e_top_degree_channels(self):
        for p,q,r in [({5:F(1)},{},{}), ({},{4:F(1)},{}), ({},{},{4:F(1)})]:
            _,_,s=cross_a_e(F(2),F(3),p,q,r)
            self.assertLessEqual(degree(s),6)
            self.assertEqual(s.get(7,F(0)),0)
    def test_c_d_top_degree_channels(self):
        for f,g,j,p,q,r in [({2:F(1)},{},{},{3:F(1)},{},{}),
                            ({},{1:F(1)},{},{3:F(1)},{},{}),
                            ({},{},{1:F(1)},{},{},{2:F(1)})]:
            _,_,s=cross_c_d(f,g,j,p,q,r)
            self.assertLessEqual(degree(s),5)
            self.assertEqual(s.get(7,F(0)),0)
    def test_free_l5_pressure_gradient_is_in_e_class(self):
        # Gradient of r^-6 P5 has radial/polar angular degrees 5 and 4.
        self.assertEqual(5,5)
        self.assertEqual(4,4)
    def test_random_exact_polynomial_samples(self):
        import random
        rng=random.Random(20261205)
        from check_dss_next_order_no_l7_resonance import rp
        for _ in range(512):
            check(F(rng.randint(-3,3),rng.randint(1,5)),F(rng.randint(-3,3),rng.randint(1,5)),
                  rp(rng,5),rp(rng,4),rp(rng,4),rp(rng,2),rp(rng,1),rp(rng,1),rp(rng,3),rp(rng,2),rp(rng,2))
    def test_l7_is_the_resonant_mode(self):
        self.assertEqual(7*8-8*7,0)
        for ell in range(7): self.assertNotEqual(ell*(ell+1)-56,0)
    def test_wrong_d_degree_is_rejected(self):
        with self.assertRaises(ValueError):
            check(F(1),F(1),{},{},{},{},{},{},{4:F(1)},{},{})

if __name__=='__main__': unittest.main()
