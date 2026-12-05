"""Exact algebra checks for drift-independent angular-momentum smoothing."""
from fractions import Fraction as Q
import unittest


class AngularMomentumSmoothingTests(unittest.TestCase):
    def test_fourier_split(self):
        # (rho^3 M^2/(6*pi^2))/Z = 2/5 at chosen radius.
        self.assertEqual(Q(12, 5)/6, Q(2, 5))
        self.assertEqual(1-Q(2, 5), Q(3, 5))
        # derivative of a^(2/3)(1-a) has sign of 2-5a
        self.assertEqual(2-5*Q(2, 5), 0)
        self.assertGreater(2-5*Q(1, 3), 0)
        self.assertLess(2-5*Q(1, 2), 0)

    def test_constant_squared_without_pi(self):
        # A^(3/2)/pi^2 = (4/5)^(3/2)*(12/5)
        a3_over_pi4 = Q(4, 5)**3 * Q(12, 5)**2
        self.assertEqual(a3_over_pi4, Q(96, 25)**2/5)
        self.assertEqual(1/a3_over_pi4, Q(25, 96)**2*5)
        # C*pi^2 = 8/(A^(3/2)/pi^2)
        self.assertEqual(64/a3_over_pi4, Q(25, 12)**2*5)

    def test_dyadic_exact_sums(self):
        for n in range(1, 13):
            exps = [Q(3, 4*2**j) for j in range(n)]
            self.assertEqual(sum(exps), Q(3, 2)*(1-Q(1, 2**n)))
            self.assertEqual(sum((j+1)*x for j,x in enumerate(exps)),
                             3-Q(3*(n+2), 2**(n+1)))

    def test_refined_product_factor(self):
        for j in range(1, 11):
            self.assertGreaterEqual(2-Q(1, 2**j), Q(3, 2))
        self.assertEqual(Q(3, 2)-Q(3, 4), Q(3, 4))

    def test_similarity_time_ceiling_cubed(self):
        # If h<=C M/(nu T)^(3/2), the squared inequality is h^2(nu T)^3<=C^2 M^2.
        h, cm, nu = Q(2), Q(16), Q(1, 4)
        self.assertEqual(h*h*(nu*16)**3, cm*cm)
        self.assertGreater(h*h*(nu*17)**3, cm*cm)


if __name__ == "__main__":
    unittest.main()
