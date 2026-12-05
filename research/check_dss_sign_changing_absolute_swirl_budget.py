"""Exact algebraic checks for the sign-changing angular-momentum audit."""
from fractions import Fraction as Q
import unittest


class AbsoluteSwirlBudgetTests(unittest.TestCase):
    def test_weight_gradient_squared(self):
        for q in [Q(0), Q(1, 100), Q(1), Q(13, 3), Q(100)]:
            self.assertEqual(9*(1+q)**2-36*q, 9*(q-1)**2)
            self.assertLessEqual(36*q/(1+q)**2, 9)

    def test_adjoint_weight_exact_maximum(self):
        for q in [Q(0), Q(1), Q(13, 3), Q(100), Q(999, 17)]:
            self.assertEqual(
                Q(27, 16)*(1+q)**2-(18*q-30),
                Q(27, 16)*(q-Q(13, 3))**2,
            )
            self.assertLessEqual((18*q-30)/(1+q)**2, Q(27, 16))
        q = Q(13, 3)
        self.assertEqual((18*q-30)/(1+q)**2, Q(27, 16))

    def test_annular_l2_gap_scaling(self):
        # B_n = lambda^(3n) B; squared dual L2 norm = lambda^(5n) C^2.
        lam, b, m, c2 = Q(2), Q(3, 5), Q(7), Q(11)
        def gap2(n):
            return max(Q(0), lam**(3*n)*b-m)**2/(lam**(5*n)*c2)
        self.assertEqual(gap2(0), 0)
        self.assertEqual(gap2(1), 0)
        self.assertGreater(gap2(2), 0)
        self.assertEqual(gap2(2), Q(157, 5)**2/(2**10*c2))

    def test_l6_similarity_exponent(self):
        p = Q(6)
        self.assertEqual((1-3/p)/2, Q(1, 4))
        self.assertEqual(1+3/(p/(p-1)), Q(7, 2))

    def test_signed_cancellation_does_not_control_absolute(self):
        signed_lobes = [Q(5, 2), -Q(5, 2)]
        self.assertEqual(sum(signed_lobes), 0)
        self.assertEqual(sum(map(abs, signed_lobes)), 5)


if __name__ == "__main__":
    unittest.main()
