"""Exact-rational checks for the quintic cutoff used in profile tail audits.

The transition p(t)=1-10t^3+15t^4-6t^5 joins the constant-one inner
cutoff to zero with matching first and second derivatives. These tests
verify the C2 endpoint joins and monotonicity exactly; they do not prove
existence or regularity of a Navier--Stokes profile.
"""
from fractions import Fraction as F
import unittest


def derivative(coefficients):
    return [F(i) * coefficients[i] for i in range(1, len(coefficients))] or [F(0)]


def evaluate(coefficients, x):
    value = F(0)
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value


class QuinticCutoffC2Tests(unittest.TestCase):
    def setUp(self):
        self.p = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
        self.dp = derivative(self.p)
        self.ddp = derivative(self.dp)

    def test_inner_join_matches_constant_one_through_second_order(self):
        self.assertEqual(evaluate(self.p, F(0)), F(1))
        self.assertEqual(evaluate(self.dp, F(0)), F(0))
        self.assertEqual(evaluate(self.ddp, F(0)), F(0))

    def test_outer_join_matches_zero_through_second_order(self):
        self.assertEqual(evaluate(self.p, F(1)), F(0))
        self.assertEqual(evaluate(self.dp, F(1)), F(0))
        self.assertEqual(evaluate(self.ddp, F(1)), F(0))

    def test_derivative_has_exact_nonpositive_factorization(self):
        # p'(t) = -30 t^2 (1-t)^2, hence p is monotone on [0,1].
        factored = [F(0), F(0), F(-30), F(60), F(-30)]
        self.assertEqual(self.dp, factored)
        for k in range(11):
            t = F(k, 10)
            self.assertLessEqual(evaluate(self.dp, t), F(0))

    def test_transition_integral_is_one_half(self):
        self.assertEqual(sum(c / F(i + 1) for i, c in enumerate(self.p)), F(1, 2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
