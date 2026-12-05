"""Exact tests of complex enclosure errors and rational coordinate allocation."""
from fractions import Fraction as F
import copy
import unittest
from complex_node_error_absorption import (
    certify_complex_enclosure,allocation_matrix,pullback_error,
)
from check_real_interval_signed_tree import matrix
from test_complex_node_weighted_realification import fixture,ri,ci
from test_mixed_interval_signed_tree import diag


def diagonal_case():
    d=fixture()
    d["radius"]=[ri("1/4")]
    return d,diag("5/4","5/4"),diag("1/4","1/4"),[[ri("1/8")]],[[ri("1/8")]]


class ErrorTests(unittest.TestCase):
    def test_diagonal_full_budget(self):
        r=certify_complex_enclosure(*diagonal_case())
        self.assertTrue(r["actual_node_enclosures_verified"])
        self.assertEqual(r["input_error_lower"],[[F(1,4),0],[0,F(1,4)]])
        self.assertEqual(r["front_error_lower"],r["input_error_lower"])
        self.assertEqual(r["row_cost_upper"],[F(1,4)])
        self.assertEqual(r["slack_lower"],[F(3,2)]*2)
        self.assertEqual(r["input_comparison"],"diagonal-psd")

    def test_offdiagonal_allocation(self):
        d={"n_real":2,"coords":[[0,None,1],[1,None,-1]],"factor":ri(1),
           "input":[[ci(1),ci()],[ci(),ci(1)]],
           "base":[[ci(),ci()],[ci(),ci()]],"pivots":[0,1],
           "pivot_value":[ri(1),ri(1)],"weight":[ri(1),ri(1)],
           "radius":[ri("1/10"),ri("1/10")],
           "positive_columns":[],"negative_columns":[]}
        I=[[ri(1),ri("-1/10")],[ri("-1/10"),ri(1)]]
        E=[[ri(0),ri("1/10")],[ri("1/10"),ri(0)]]
        r=certify_complex_enclosure(d,I,diag(0,0),E,diag(0,0))
        self.assertEqual(r["input_comparison"],"entrywise")
        self.assertEqual(r["row_cost_upper"],[F(1,10)]*2)
        self.assertEqual(r["slack_lower"],[F(9,10)]*2)

    def test_reject_undercoverage_and_budget(self):
        d,I,H,E,G=diagonal_case()
        with self.assertRaisesRegex(ValueError,"input error comparison"):
            certify_complex_enclosure(d,I,H,[[ri("1/16")]],G)
        with self.assertRaisesRegex(ValueError,"front error comparison"):
            certify_complex_enclosure(d,I,H,E,[[ri("1/16")]])
        with self.assertRaisesRegex(ValueError,"combined radius"):
            certify_complex_enclosure(d,I,H,[[ri("1/4")]],G)
        with self.assertRaisesRegex(ValueError,"negative comparison error"):
            certify_complex_enclosure(d,I,H,[[ri("-1/8")]],G)
        with self.assertRaisesRegex(ValueError,"input error comparison"):
            certify_complex_enclosure(d,I,H,[[["1/16","1/8"]]],G)

    def test_allocation_norm_and_alias(self):
        coords=[[0,1,1],[1,1,-1]]
        P=allocation_matrix(coords,2)
        self.assertEqual(P,[[F(7,10),F(7,10)],[0,1]])
        C=matrix([[ri(1),ri(0)],[ri(0),ri(2)]],2)
        B=pullback_error(coords,P,C,F(3),2)
        self.assertEqual(B,[[3,0],[0,15]])
        with self.assertRaisesRegex(ValueError,"row norm"):
            allocation_matrix(coords,2,[[1,1],[0,1]])
        with self.assertRaisesRegex(ValueError,"support"):
            allocation_matrix(coords,2,[[0,1],[1,0]])

    def test_zero_error_direct_comparisons(self):
        d=fixture()
        r=certify_complex_enclosure(d,diag("3/2","3/2"),diag(0,0),[[ri(0)]],[[ri(0)]])
        self.assertEqual(r["row_cost_upper"],[0])
        self.assertEqual(r["slack_lower"],[2,2])

if __name__=="__main__":
    unittest.main()
