"""Exact regressions for metric-optimal witness discovery."""
from fractions import Fraction as F
import unittest
from check_b41_metric_multipliers import (
    sqrt_upper,inverse_spd,choose_multipliers,automatic_certificate)
from check_b41_lifted_schur import certificate

class Tests(unittest.TestCase):
    def test_dyadic_bounds(self):
        for bits in (1,5,12,24):
            e=F(1,1<<bits)
            for p in range(20):
                for q in range(1,11):
                    a=F(p,q)
                    h=sqrt_upper(a,bits)
                    self.assertGreater(h*h,a)
                    self.assertLessEqual((h-e)**2,a)

    def test_inverse(self):
        X=inverse_spd([[2,1],[1,2]])
        self.assertEqual(X,[[F(2,3),F(-1,3)],[F(-1,3),F(2,3)]])

    def test_automatic_anisotropic(self):
        A,M,w,upper=automatic_certificate(
            [2,F(1,4)],[[1,1],[1,-1]],[[0],[0]],[[1],[0]],F(1,4),2)
        self.assertLess(upper,1)
        self.assertGreater(w[0],0)
        self.assertEqual((M,w),certificate(
            [2,F(1,4)],[[1,1],[1,-1]],[[0],[0]],[[1],[0]],A,F(1,4),2))

    def test_trace_infimum_nonzero(self):
        # beta=2, ell_1=1, ell_2=2, radii=1/2,1/4 -> optimum 9.
        K=[[1],[2]]
        C=[[2],[0]]
        R=[[F(1,2)],[F(1,4)]]
        A,U=choose_multipliers(K,C,R,[[1]],24)
        w=1-sum(R[i][0]**2/A[i][0] for i in range(2))
        cost=A[0][0]+4*A[1][0]+4/w
        self.assertGreaterEqual(cost,9)
        self.assertLessEqual(cost,U)
        self.assertLess(U,9+F(1,10000))

    def test_zero_generator_and_zero_center(self):
        A,M,w,U=automatic_certificate([2,1],[[1],[0]],[[0],[0]],
                                      [[1],[1]],0,1,24)
        self.assertLess(U,1)
        self.assertGreater(w[0],0)
        self.assertGreater(A[1][0],0)
        self.assertGreater(M[0][0],0)

    def test_zero_radii(self):
        A,M,w,U=automatic_certificate([3],[[1]],[[1]],[[0]])
        self.assertEqual(A,[[0]])
        self.assertEqual(M,[[2]])
        self.assertEqual(w,[1])

    def test_scalar_boundary_rejection(self):
        with self.assertRaises(ValueError):
            automatic_certificate([1],[[1]],[[0]],[[1]])

    def test_bad_inputs(self):
        for g in ([[0]], [[-1]], [[1,2],[0,1]]):
            with self.assertRaises(ValueError):
                inverse_spd(g)
        for bits in (0,65,True):
            with self.assertRaises(ValueError):
                sqrt_upper(1,bits)
        with self.assertRaises(ValueError):
            choose_multipliers([[1]],[[0]],[[-1]],[[1]])

if __name__=="__main__":
    unittest.main(verbosity=2)
