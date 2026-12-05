#!/usr/bin/env python3
"""Exact-rational regressions for the B.41 interval-subspace sufficient test."""
import unittest
from fractions import Fraction as F
from itertools import product
from check_b41_interval_positive_subspace import certify


class IntervalSubspace(unittest.TestCase):
    def test_rank_two_but_positive_index_one(self):
        self.assertEqual(certify([1,1], [[0],[1]],
            [[[1,1],[0,0]], [[0,0],["1/3","1/2"]]]), [F(3,4)])

    def test_exact_kernel_nonorthogonal_basis(self):
        self.assertEqual(certify([1,2,3], [[1,1],[-1,0],[0,1]],
            [[[1,1],[1,1],[-1,-1]]]), [F(3),F(11,3)])

    def test_uncertainty_breaks_midpoint_rank(self):
        self.assertEqual(certify([1,1], [[0],[1]],
            [[[1,1],[0,0]], [[0,0],["-1/10","1/10"]]]), [F(99,100)])
        with self.assertRaises(ValueError):
            certify([1,1], [[0],[1]],
                [[[1,1],[0,0]], [[0,0],[-2,2]]])

    def test_weighted_young_improves(self):
        args = ([1,100], [[1,0],[0,1]], [[["3/5","3/5"],[6,6]]])
        with self.assertRaises(ValueError):
            certify(*args)
        self.assertEqual(certify(*args, weights=[1,"1/10"]), [F(7,25),F(28)])

    def test_equality_fails(self):
        with self.assertRaises(ValueError):
            certify([1], [[1]], [[[1,1]]])

    def test_dependent_basis_fails(self):
        with self.assertRaises(ValueError):
            certify([1,1], [[1,2],[0,0]], [])

    def test_negative_interval_products_and_corners(self):
        d=[F(5),F(6)]
        K=[[1,-1],[0,1]]
        cols=[[[F(-1,3),F(1,4)],[F(-1,5),F(2,5)]]]
        self.assertTrue(all(p>0 for p in certify(d,K,cols)))
        for y in product(*cols[0]):
            for z in product(range(-3,4), repeat=2):
                if z==(0,0):
                    continue
                x=[sum(K[i][j]*z[j] for j in range(2)) for i in range(2)]
                q=sum(d[i]*x[i]**2 for i in range(2))-sum(y[i]*x[i] for i in range(2))**2
                self.assertGreater(q,0)

    def test_malformed_input(self):
        for args in [
            ([0],[[1]],[]),
            ([1],[[1]],[[[1,0]]]),
            ([1],[[1]],[[[0.0,1]]]),
            ([1],[[1]],[[[0,1],[0,1]]]),
            ([1],[[1]],[],[0]),
            ([1],[[1]],[[[False,1]]]),
        ]:
            with self.assertRaises(ValueError):
                certify(*args)


if __name__ == "__main__":
    unittest.main()
