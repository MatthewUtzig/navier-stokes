import unittest
from fractions import Fraction

from low_band_persistence_receipt import low_band_persistence, one_low_band_debt
from multiband_spectral_debt import spectral_debt_at_mean


class LowBandTests(unittest.TestCase):
    def test_exact_force_constant_check(self):
        self.assertGreater(5*Fraction(157,50)*Fraction(173,100),27)
        self.assertLess(Fraction(173,100)**2,3)
        with self.assertRaises(ValueError):
            low_band_persistence("1/10",1,1,1,"1/2","1/28")
        with self.assertRaises(ValueError):
            low_band_persistence("1/10",4,1,1,"1/2","1/27")

    def test_positive_uniform_persistence(self):
        result=low_band_persistence("1/10",1,1,1,"1/2","1/27")
        r,a=map(Fraction,(result["low_norm_lower"],result["low_fraction_lower"]))
        self.assertTrue(Fraction(41,100)<r<Fraction(42,100))
        self.assertTrue(Fraction(17,100)<a<=r*r)
        debt=Fraction(one_low_band_debt(1,str(a),2,1))
        self.assertGreater(debt,Fraction(1,10))

    def test_monotone_conservative_inputs(self):
        base=low_band_persistence("1/10",1,1,1,"1/2","1/27")
        for args in [("1/10",1,2,1,"1/2","1/27"),
                     ("1/10",1,1,2,"1/2","1/27"),
                     ("1/10",1,1,1,"2/5","1/27"),
                     ("1/10",1,1,1,"1/2","1/20")]:
            result=low_band_persistence(*args)
            self.assertLessEqual(Fraction(result["low_fraction_lower"]),
                                 Fraction(base["low_fraction_lower"]))

    def test_zero_floor_long_interval(self):
        self.assertEqual(low_band_persistence("1/10",1,100,1,"1/2","1/27"),
                         {"low_norm_lower":"0","low_fraction_lower":"0"})

    def test_one_band_sharp_fixed_mean(self):
        for alpha in ("1/5","1/2","3/4"):
            for q in (2,3,5):
                debt=one_low_band_debt(1,alpha,q,1)
                abstract=spectral_debt_at_mean(q,[{"mass":alpha,"lo":0,"hi":1}])
                self.assertEqual(Fraction(debt),Fraction(abstract["debt"]))

    def test_debt_uses_only_lower_mean(self):
        self.assertEqual(one_low_band_debt(1,"1/5",2,1),"1/8")
        self.assertEqual(one_low_band_debt(2,"1/5",2,1),"1/4")
        self.assertGreater(Fraction(one_low_band_debt(1,"1/5",3,1)),Fraction(1,8))
        self.assertEqual(one_low_band_debt(1,"1/5",1,1),"0")
        self.assertEqual(one_low_band_debt(1,0,2,1),"0")

    def test_invalid_inputs(self):
        for args in [(0,1,1,1,"1/2","1/27"),
                     ("1/10",0,1,1,"1/2","1/27"),
                     ("1/10",1,1,1,2,"1/27"),
                     ("1/10",1,1,1,True,"1/27"),
                     ("1/10",1,1,1,0.5,"1/27")]:
            with self.subTest(args=args),self.assertRaises(ValueError):
                low_band_persistence(*args)
        with self.assertRaises(ValueError):
            one_low_band_debt(1,1,2,1)
        with self.assertRaises(ValueError):
            one_low_band_debt(1,"3/2",2,1)


if __name__=="__main__":
    unittest.main()
