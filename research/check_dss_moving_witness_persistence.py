"""Rational finite-window lower bounds; not a PDE/trajectory verifier."""
from fractions import Fraction as F
import unittest


def rat(v):
    if isinstance(v, (float, bool)):
        raise ValueError("use rational inputs")
    return F(v)


def window(a, k, A, B, d, E, sqrt_upper):
    """Equation (3), supplied outward bound on sqrt(d*E/3)."""
    a,k,A,B,d,E,q = map(rat, (a,k,A,B,d,E,sqrt_upper))
    if min(a,k,d)<=0 or min(A,B,E,q)<0 or q*q<d*E/3:
        raise ValueError("invalid input or non-outward root bound")
    return d*max(F(0),a-A*q-B*E)/k


def linear_envelope(a,k,A,B,H,M,sqrt_M_upper):
    """Equation (4), alpha=1, optimizing certified quadratic."""
    a,k,A,B,H,M,q=map(rat,(a,k,A,B,H,M,sqrt_M_upper))
    if min(a,k,H)<=0 or min(A,B,M,q)<0 or q*q<M:
        raise ValueError("invalid input or non-outward root bound")
    C=A*q+B*M
    d=min(H,a/C) if C else H
    return d,d*(a-C*d/2)/k


class Checks(unittest.TestCase):
    def test_zero_energy(self):
        self.assertEqual(window(2,3,5,7,4,0,0),F(8,3))

    def test_positive(self):
        self.assertEqual(window(5,2,1,1,3,1,1),F(9,2))

    def test_no_false_positive(self):
        self.assertEqual(window(1,1,1,1,3,1,1),0)

    def test_reject_inward(self):
        with self.assertRaises(ValueError):
            window(10,1,1,1,3,1,F(99,100))

    def test_zero_energy_envelope(self):
        self.assertEqual(linear_envelope(2,3,5,7,4,0,0),(4,F(8,3)))

    def test_interior_optimizer(self):
        d,L=linear_envelope(2,1,1,1,10,1,1)
        self.assertEqual((d,L),(1,1))
        C=2
        for x in [F(i,10) for i in range(1,101)]:
            self.assertLessEqual(x*(2-C*x/2),L)

    def test_clipped_optimizer(self):
        self.assertEqual(linear_envelope(2,1,1,1,F(1,2),1,1),
                         (F(1,2),F(3,4)))

    def test_bad_energy_or_root(self):
        for args in [(1,1,1,1,1,-1,1),(1,1,1,1,1,2,1)]:
            with self.assertRaises(ValueError):
                linear_envelope(*args)

    def test_reject_float(self):
        with self.assertRaises(ValueError):
            window(1.,1,1,1,1,1,1)

    def test_duration_receipt(self):
        # alpha=1, C=2, a=2, d=1: each block pays a*d/(2*K).
        d,L=linear_envelope(2,3,1,1,2,1,1)
        self.assertEqual(L,2*d/(2*3))


if __name__=="__main__":
    unittest.main()
