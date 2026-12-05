#!/usr/bin/env python3
from fractions import Fraction as F
import unittest
from check_b41_box_vertex_positivity import certify

I = [[1,0],[0,1]]
BOX = [[["59/100","61/100"],["59/100","61/100"]],
       [["59/100","61/100"],["-61/100","-59/100"]]]


class VertexOracleTests(unittest.TestCase):
    def test_sign_cancellation_box(self):
        result = certify([1,1], I, BOX, eta="6/25")
        self.assertEqual(result["vertices"],16)
        self.assertEqual(result["dimension"],2)
        self.assertGreater(result["min_pivot_diagnostic"],0)

    def test_midpoint_not_enough(self):
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            certify([1],[[1]],[[[0,"3/2"]]])

    def test_strict_boundary(self):
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            certify([1],[[1]],[[[1,1]]])

    def test_margin_boundary(self):
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            certify([1],[[1]],[[["1/2","1/2"]]],eta="3/4")

    def test_exact_sign_cancellation(self):
        c = [[["3/5","3/5"],["3/5","3/5"]],
             [["3/5","3/5"],["-3/5","-3/5"]]]
        r = certify([1,1],I,c)
        self.assertEqual(r["vertices"],1)
        self.assertEqual(r["min_pivot_diagnostic"],F(7,25))

    def test_rectangular_basis(self):
        r = certify([1,2],[[0],[1]],[[[-9,9],[0,1]]],eta="1/2")
        self.assertEqual(r["dimension"],1)
        self.assertEqual(r["min_pivot_diagnostic"],F(1,2))

    def test_dependent_basis(self):
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            certify([1,1],[[1,1],[0,0]],[])

    def test_no_columns(self):
        self.assertEqual(certify([1,2],I,[])["vertices"],1)

    def test_budget(self):
        with self.assertRaisesRegex(ValueError,"vertex budget"):
            certify([1,1],I,BOX,max_vertices=8)
        with self.assertRaisesRegex(ValueError,"invalid vertex budget"):
            certify([1,1],I,BOX,max_vertices=8192)

    def test_malformed(self):
        cases = [([0],[[1]],[]),([1],[[1]],[[[2,1]]]),
                 ([1],[[1]],[[[0.0,1]]]),([1],[[True]],[]),
                 ([1],[[1]],[[[0,1],[0,1]]])]
        for args in cases:
            with self.subTest(args=args), self.assertRaises(ValueError):
                certify(*args)
        with self.assertRaises(ValueError):
            certify([1],[[1]],[],eta=-1)

    def test_work_cap(self):
        n=128
        K=[[int(i==j) for j in range(n)] for i in range(n)]
        with self.assertRaisesRegex(ValueError,"arithmetic work"):
            certify([1]*n,K,[])


if __name__ == "__main__":
    unittest.main(verbosity=2)
