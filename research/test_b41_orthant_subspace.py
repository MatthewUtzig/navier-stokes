#!/usr/bin/env python3
import unittest
from fractions import Fraction as F
from check_b41_interval_positive_subspace import certify, projection_data, positive_pivots
from check_b41_orthant_subspace import certify_orthants


class OrthantTest(unittest.TestCase):
    def test_diagonal_one_check_no_weights(self):
        args=([1,100], [[1,0],[0,1]], [[["3/5","3/5"],[6,6]]])
        with self.assertRaises(ValueError):
            certify(*args)
        self.assertEqual(certify_orthants(*args,max_patterns=1),(1,F(16,25)))

    def test_mixed_sign_orthant_is_essential(self):
        # G=[[2,1],[1,2]], R=[4/5,4/5]; positive signs alone pass.
        args=([1,1,1], [[1,0],[1,1],[0,1]],
              [[["-4/5","4/5"],[0,0],["-4/5","4/5"]]])
        G,R=projection_data(*args)
        B=[[R[0][i]*R[0][j] for j in range(2)] for i in range(2)]
        self.assertTrue(all(p>0 for p in positive_pivots(
            [[G[i][j]-B[i][j] for j in range(2)] for i in range(2)])))
        with self.assertRaises(ValueError):
            certify_orthants(*args)
        # Actual interval corner Y=(4/5,0,-4/5), z=(1,-1):
        # q(Kz)=2-64/25=-14/25.
        self.assertEqual(2-F(8,5)**2,F(-14,25))

    def test_components_and_cap(self):
        args=([1,1,1], [[1,0,0],[1,1,0],[0,0,1]],
              [[["-1/10","1/10"],["-1/10","1/10"],[0,0]]])
        self.assertEqual(certify_orthants(*args,max_patterns=2)[0],2)
        with self.assertRaisesRegex(ValueError,"cap exceeded"):
            certify_orthants(*args,max_patterns=1)

    def test_zero_residual_nondiagonal_gram(self):
        self.assertEqual(certify_orthants([1,2,3],[[1,1],[-1,0],[0,1]],
            [[[1,1],[1,1],[-1,-1]]]),(1,F(3)))

    def test_strictness_and_bad_cap(self):
        with self.assertRaises(ValueError):
            certify_orthants([1],[[1]],[[[1,1]]])
        with self.assertRaises(ValueError):
            certify_orthants([1],[[1]],[],max_patterns=True)

    def test_weighted_success_implies_orthant_success_examples(self):
        # Non-diagonal Gram, mixed signs, exact rational parameters.
        for a in range(1,6):
            for b in range(1,6):
                args=([2,3,4],[[1,0],[1,1],[0,1]],
                      [[[-F(a,10),F(a,10)],[0,0],[-F(b,10),F(b,10)]]])
                self.assertTrue(all(p>0 for p in certify(*args)))
                self.assertGreater(certify_orthants(*args)[1],0)


if __name__=="__main__":
    unittest.main()
