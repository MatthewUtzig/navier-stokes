import unittest
from fractions import Fraction

from frequency_bkm_receipt import (
    frequency_bkm_lower, log_bounds, separated_spectrum_debt,
)


def log_reference(r):
    # Independent unscaled atanh expansion; only used for moderate r.
    z = (r-1)/(r+1)
    total = sum((2*z**(2*j+1)/Fraction(2*j+1) for j in range(100)), Fraction(0))
    tail = 2*abs(z)**201/(201*(1-z*z))
    return total-tail, total+tail


class FrequencyReceiptTests(unittest.TestCase):
    def test_log_exact_zero(self):
        self.assertEqual(log_bounds(1), ("0", "0"))

    def test_log_enclosure_against_independent_series(self):
        for r in (Fraction(1,3), Fraction(1,2), Fraction(2,3),
                  Fraction(3,2), Fraction(2), Fraction(3)):
            lo, hi = map(Fraction, log_bounds(str(r)))
            rlo, rhi = log_reference(r)
            self.assertLessEqual(lo, rlo)
            self.assertGreaterEqual(hi, rhi)
            self.assertLess(hi-lo, Fraction(1,10**10))

    def test_log_dyadic_scaling_large_and_small(self):
        a,b = map(Fraction, log_bounds(2**200))
        c,d = map(Fraction, log_bounds("1/"+str(2**200)))
        self.assertTrue(Fraction(138) < a <= b < 139)
        self.assertTrue(-139 < c <= d < -138)
        self.assertEqual((c,d),(-b,-a))

    def test_spectral_gap_exact_and_stronger(self):
        debt = Fraction(separated_spectrum_debt(2,"1/10","1/10",1,5,4))
        self.assertEqual(debt, Fraction(2,5))
        # The ordinary independent-pair lower bound loses a factor 5.
        pair_only = 2*Fraction(1,10)**2*16/4
        self.assertEqual(debt,5*pair_only)

    def test_spectral_sharp_abstract_measure(self):
        # 10% at 1, 10% at 5, the rest at midpoint 3.
        q = Fraction(3)
        variance = Fraction(1,10)*(1-q)**2+Fraction(1,10)*(5-q)**2
        self.assertEqual(Fraction(separated_spectrum_debt(1,"1/10","1/10",1,5,3)),
                         variance/q)
        self.assertEqual(separated_spectrum_debt(1,0,0,1,5,3), "0")

    def test_increasing_frequency(self):
        mass = Fraction(frequency_bkm_lower(1,4,"1/100",0))
        self.assertTrue(Fraction(6,5) < mass < Fraction(121,100))

    def test_decreasing_frequency_and_compensation(self):
        self.assertEqual(frequency_bkm_lower(2,1,"1/100",0), "0")
        self.assertGreater(Fraction(frequency_bkm_lower(2,1,1,1)), 1)

    def test_constant_frequency_positive_spectral_debt(self):
        mass = Fraction(frequency_bkm_lower(3,3,"1/10","2/5"))
        self.assertLessEqual(mass, Fraction(53,765))
        self.assertLess(Fraction(53,765)-mass, Fraction(1,2**40))
        self.assertLess(265**2,3*153**2)

    def test_monotone_enclosure(self):
        m1 = Fraction(frequency_bkm_lower(1,4,1,1))
        m2 = Fraction(frequency_bkm_lower(2,3,1,"1/2"))
        self.assertLess(m2,m1)

    def test_invalid_inputs(self):
        for bad in (True, 1.0, "nan", "1e2", "-1", 0, "1/0"):
            with self.subTest(bad=bad), self.assertRaises((ValueError, ZeroDivisionError)):
                frequency_bkm_lower(bad,1,1,0)
        for args in [(1,"3/4","3/4",1,5,4),(1,0,0,5,1,4),
                     (0,0,0,1,5,4),(1,0,0,1,5,0),(1,-1,1,1,5,4)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                separated_spectrum_debt(*args)


if __name__ == "__main__":
    unittest.main()
