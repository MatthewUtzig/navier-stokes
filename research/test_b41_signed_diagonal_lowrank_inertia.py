"""Exact dense comparison and analytical signed-diagonal regressions."""
from fractions import Fraction as F
import random
import unittest

from b41_adaptive_index_cover import inertia, normalize
from b41_signed_diagonal_lowrank_inertia import signed_diagonal_inertia
from b41_lifted_index_bound import (
    lifted_factors, lifted_lower_matrix, lifted_positive_index, certify,
)


def dense(alpha, c, weights):
    n = len(alpha)
    return [[(alpha[i] if i == k else F(0)) -
             sum((w*x*y for w, x, y in zip(weights,c[i],c[k])), F(0))
             for k in range(n)] for i in range(n)]


class SignedDiagonalTests(unittest.TestCase):
    def test_zero_and_mixed_pivots(self):
        self.assertEqual(signed_diagonal_inertia([0, 0], [[1], [1]], [2]),
                         (0, 1, 1))
        self.assertEqual(signed_diagonal_inertia([1, 0], [[1], [1]], [1]),
                         (1, 1, 0))
        self.assertEqual(signed_diagonal_inertia([0, 1], [[1], [0]], [2]),
                         (1, 1, 0))
        self.assertEqual(signed_diagonal_inertia([1, 0, -1], [[], [], []], []),
                         (1, 1, 1))
        self.assertEqual(signed_diagonal_inertia([1, 1], [[1], [0]], [1]),
                         (1, 0, 1))

    def test_large_rectangular_known_inertia(self):
        a = [1]*120+[-1]*4+[0]*4
        c = [[int(i == j) for j in (0, 120, 124)] for i in range(128)]
        self.assertEqual(signed_diagonal_inertia(a, c, [2, 1, 1]), (119, 6, 3))

    def test_rank_deficient_zero_rows(self):
        a = [0, 0, 0, 2, -3, 1]
        c = [[1,2,3],[2,4,6],[0,0,0],[1,-1,0],[3,1,2],[0,1,1]]
        w = [F(1,2), F(3,2), 2]
        self.assertEqual(signed_diagonal_inertia(a,c,w), inertia(dense(a,c,w)))

    def test_random_exact_dense_comparisons(self):
        rng = random.Random(5952026)
        zero_cases = 0
        for _ in range(420):
            n,m = rng.randint(1,8),rng.randint(0,5)
            a = [F(rng.randint(-2,2),rng.randint(1,3)) for _ in range(n)]
            c = [[F(rng.randint(-3,3),rng.randint(1,3)) for _ in range(m)]
                 for _ in range(n)]
            w = [F(rng.randint(1,4),rng.randint(1,4)) for _ in range(m)]
            zero_cases += int(0 in a)
            self.assertEqual(signed_diagonal_inertia(a,c,w), inertia(dense(a,c,w)))
        self.assertGreater(zero_cases, 200)
        print("dense inertia comparisons: 420; with zero diagonal:",zero_cases)

    def test_lift_integration(self):
        rng = random.Random(5952027)
        for _ in range(64):
            d = [F(rng.randint(1,5),2) for _ in range(5)]
            y = []
            for i in range(5):
                row=[]
                for j in range(2):
                    c=F(rng.randint(-4,4),4)
                    r=F(rng.randint(0,2),8)
                    row.append((c-r,c+r))
                y.append(row)
            d,y,tau,_=normalize(d,y,F(3,4),2)
            a,c,w=lifted_factors(d,y,tau)
            self.assertEqual(dense(a,c,w),lifted_lower_matrix(d,y,tau))
            self.assertEqual(lifted_positive_index(d,y,tau),inertia(dense(a,c,w))[0])
        y=[[(0,0)],[(2,2)],[(0,0)]]
        self.assertEqual(certify([1,1,1],y,1,1)["status"],"CERTIFIED")

    def test_guardrails(self):
        for a,c,w in (([1],[[1]],[0]),([1],[[1]],[-1]),
                      ([1],[[1]],[]),([True],[[1]],[1]),
                      ([1],[[0.5]],[1]),([1]*129,[[]]*129,[]),
                      ([2**129],[[]],[])):
            with self.assertRaises(ValueError):
                signed_diagonal_inertia(a,c,w)


if __name__ == "__main__":
    unittest.main()
