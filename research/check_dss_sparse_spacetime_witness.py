"""Exact arithmetic regression checks for the sparse DSS witness transfer.

This does not validate a PDE trajectory, a profile or distributional
convergence, or infer divergence from a finite set of blocks.
"""
from fractions import Fraction as F
import unittest


def bkm_floor(a, k, deficits):
    """Finite block floor, accepting exact rational inputs only."""
    a, k = F(a), F(k)
    if a <= 0 or k <= 0:
        raise ValueError("positive witness and test norm required")
    ds = [F(d) for d in deficits]
    if any(d < 0 for d in ds):
        raise ValueError("negative error budget")
    return sum((max(F(0), a - d) for d in ds), F(0)) / k


def q_critical(inv_p, derivative_order):
    """q for velocity (order=0) or vorticity (order=1); exclude endpoints."""
    r = F(inv_p)
    if derivative_order not in (0, 1) or r < 0:
        raise ValueError("invalid inverse p or order")
    alpha = (1 + derivative_order - 3*r) / 2
    if alpha <= 0 or alpha > 1:
        raise ValueError("outside finite critical ray")
    return 1 / alpha


class Checks(unittest.TestCase):
    def test_nonuniform(self):
        self.assertEqual(bkm_floor(2, 3, [0, 5, 1, F(1, 2)]), F(3, 2))

    def test_sparse(self):
        ds = [0 if i in (1, 2, 4, 8, 16) else 4 for i in range(32)]
        self.assertEqual(bkm_floor(2, 5, ds), 2)

    def test_cancellation_not_counted(self):
        self.assertEqual(bkm_floor(1, 2, [1, 2, 3]), 0)

    def test_exact_threshold(self):
        self.assertEqual(bkm_floor(1, 7, [1-F(1, 10**20)]), F(1, 7*10**20))

    def test_empty(self):
        self.assertEqual(bkm_floor(1, 1, []), 0)

    def test_invalid(self):
        for args in [(0, 1, []), (1, 0, []), (1, 1, [-1])]:
            with self.assertRaises(ValueError):
                bkm_floor(*args)

    def test_velocity_ray(self):
        for r, q in [(0, 2), (F(1, 6), 4), (F(1, 4), 8), (F(1, 9), 3)]:
            self.assertEqual(q_critical(r, 0), q)
            self.assertEqual(F(q)*(1-3*r)/2, 1)

    def test_vorticity_ray(self):
        for r, q in [(0, 1), (F(1, 3), 2), (F(1, 2), 4), (F(1, 6), F(4, 3))]:
            self.assertEqual(q_critical(r, 1), q)
            self.assertEqual(F(q)*(2-3*r)/2, 1)

    def test_excluded_endpoints(self):
        for r, order in [(F(1, 3), 0), (F(2, 3), 1), (-1, 0), (0, 2)]:
            with self.assertRaises(ValueError):
                q_critical(r, order)


if __name__ == "__main__":
    unittest.main()
