#!/usr/bin/env python3
from fractions import Fraction as F
import unittest
from check_dss_next_order_l7_cross_resonance import check, cross_cd, degree


class NextL7CrossResonanceTests(unittest.TestCase):
    def test_each_top_degree_channel(self):
        cases = [
            (({2:F(1)},{},{},{5:F(1)},{},{}), F(56)),
            (({2:F(1)},{},{},{},{4:F(1)},{}), F(-46)),
            (({},{1:F(1)},{},{5:F(1)},{},{}), F(-51)),
            (({},{1:F(1)},{},{},{4:F(1)},{}), F(42)),
            (({},{},{1:F(1)},{},{},{4:F(1)}), F(-30)),
        ]
        for args, expected in cases:
            source=check(*args)
            self.assertEqual(source.get(7,F(0)),expected)

    def test_generic_exact_coefficients(self):
        f={0:F(1,3),1:F(-2,5),2:F(7,4)}
        g={0:F(2,3),1:F(-5,7)}
        j={0:F(-1,2),1:F(3,8)}
        p={0:F(1),2:F(-2,3),5:F(4,7)}
        q={0:F(-3,5),1:F(2,7),4:F(5,9)}
        r={0:F(2,5),4:F(-3,4)}
        source=check(f,g,j,p,q,r)
        expected=(56*f[2]*p[5]-46*f[2]*q[4]-51*g[1]*p[5]
                  +42*g[1]*q[4]-30*j[1]*r[4])
        self.assertEqual(source.get(7,F(0)),expected)
        self.assertLessEqual(degree(source),7)

    def test_l7_is_resonant_at_radial_degree_minus_eight(self):
        self.assertEqual(7*8-8*7,0)

    def test_lower_modes_are_nonresonant(self):
        for ell in range(7):
            self.assertNotEqual(ell*(ell+1)-56,0)

    def test_high_degrees_rejected(self):
        with self.assertRaises(ValueError):
            check({3:F(1)},{},{},{},{},{})
        with self.assertRaises(ValueError):
            check({},{},{},{6:F(1)},{},{})


if __name__ == '__main__':
    unittest.main()
