#!/usr/bin/env python3
import unittest
from fractions import Fraction as F
from check_b41_box_vertex_positivity import certify
from check_b41_grouped_vertex_majorants import certify_grouped


def example():
    n=8
    K=[[int(i==j) for j in range(n)] for i in range(n)]
    cols,groups=[],[]
    for g in range(4):
        for j in range(2):
            c=[[0,0] for _ in range(n)]
            c[2*g]=["59/100","61/100"]
            c[2*g+1]=["59/100","61/100"] if j==0 else ["-61/100","-59/100"]
            cols.append(c)
        M=[[F(19,25) if i==j and i//2==g else 0 for j in range(n)] for i in range(n)]
        groups.append(([2*g,2*g+1],M))
    return [1]*n,K,cols,groups


class GroupedTests(unittest.TestCase):
    def test_grouped_beats_full_budget(self):
        d,K,C,groups=example()
        with self.assertRaisesRegex(ValueError,"vertex budget"):
            certify(d,K,C,eta="23/100")
        r=certify_grouped(d,K,C,groups,eta="23/100")
        self.assertEqual(r["group_vertices"],64)
        self.assertEqual(r["dimension"],8)
        self.assertEqual(r["min_pivot_diagnostic"],F(1,100))

    def test_exact_psd_zero_pivots(self):
        r=certify_grouped([2,2],[[1,0],[0,1]],[[[1,1],[0,0]]],
                          [([0],[[1,0],[0,0]])])
        self.assertEqual(r["min_pivot_diagnostic"],1)

    def test_zero_pivot_offdiag_rejected(self):
        with self.assertRaisesRegex(ValueError,"nonzero row"):
            certify_grouped([3,3],[[1,0],[0,1]],[[[0,0],[0,0]]],
                            [([0],[[0,1],[1,2]])])

    def test_nonpositive_global(self):
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            certify_grouped([1],[[1]],[[[1,1]]],[([0],[[1]])])

    def test_endpoint_rejection(self):
        with self.assertRaisesRegex(ValueError,"negative"):
            certify_grouped([4],[[1]],[[[0,2]]],[([0],[[1]])])

    def test_missing_and_duplicate(self):
        with self.assertRaisesRegex(ValueError,"missing"):
            certify_grouped([2],[[1]],[[[0,0]]],[])
        with self.assertRaisesRegex(ValueError,"duplicate"):
            certify_grouped([2],[[1]],[[[0,0]]],[([0,0],[[0]])])

    def test_bad_majorant(self):
        with self.assertRaisesRegex(ValueError,"nonsymmetric"):
            certify_grouped([3,3],[[1,0],[0,1]],[[[0,0],[0,0]]],
                            [([0],[[1,1],[0,1]])])

    def test_group_budget(self):
        d,K,C,groups=example()
        with self.assertRaisesRegex(ValueError,"total vertex budget"):
            certify_grouped(d,K,C,groups,max_total_vertices=32)

    def test_no_columns(self):
        self.assertEqual(certify_grouped([2],[[1]],[],[])["group_vertices"],0)

    def test_no_floats_or_bool_indices(self):
        with self.assertRaises(ValueError):
            certify_grouped([2],[[1]],[[[0,1]]],[([True],[[1]])])
        with self.assertRaises(ValueError):
            certify_grouped([2],[[1]],[[[0,1]]],[([0],[[1.0]])])


if __name__=="__main__":
    unittest.main(verbosity=2)
