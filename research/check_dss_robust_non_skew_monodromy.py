#!/usr/bin/env python3
"""Numerical smoke checks for the scalar constant-coefficient specialization.

This checks the formula and Neumann bound; it is not interval arithmetic.
"""
import math
import unittest


def scalar_periodic_initial(lam: float, h: float, period: float, forcing: float) -> float:
    """Exact c(0) for c' + (lam+h)c = forcing, c(period)=c(0)."""
    a = lam + h
    if a == 0.0:
        raise ValueError("resonant scalar case is excluded")
    # c(0) = forcing/a for the constant periodic solution.
    return forcing / a


class RobustMonodromyScalarTests(unittest.TestCase):
    def test_constant_solution_matches_monodromy_formula(self):
        lam, h, period, forcing = 1.25, -0.2, 2.0, 3.5
        eta = abs(h) * period
        self.assertLess(eta, lam * period)
        q = math.exp(-lam * period + eta)
        self.assertLess(q, 1.0)

        # U(t)=exp(-h*t), M=exp(-h*S), and
        # G=forcing*integral_0^S exp((lam+h)t)dt.
        a = lam + h
        G = forcing * math.expm1(a * period) / a
        M = math.exp(-h * period)
        c0_monodromy = (
            math.exp(-lam * period) * M * G
            / (1.0 - math.exp(-lam * period) * M)
        )
        c0_direct = scalar_periodic_initial(lam, h, period, forcing)
        self.assertAlmostEqual(c0_monodromy, c0_direct, places=12)

    def test_neumann_bound_controls_inverse_factor(self):
        lam, h, period = 0.8, 0.1, 1.5
        eta = abs(h) * period
        q = math.exp(-lam * period + eta)
        actual = 1.0 / abs(1.0 - math.exp(-(lam + h) * period))
        bound = 1.0 / (1.0 - q)
        self.assertLessEqual(actual, bound + 1e-14)

    def test_damping_budget_is_strict(self):
        lam, period = 0.5, 3.0
        for h in (-0.49, 0.0, 0.49):
            self.assertLess(abs(h) * period, lam * period)
        self.assertGreaterEqual(abs(0.5) * period, lam * period)


if __name__ == "__main__":
    unittest.main()
