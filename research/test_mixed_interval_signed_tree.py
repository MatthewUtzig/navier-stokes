"""Regression tests for the mixed tree and weighted terminal chain."""
from fractions import Fraction as F
from random import Random
import copy
import unittest
from b41_descartes_index import ZERO
from b41_basis_free_terminal_metric import terminal_certificate
from b41_weighted_terminal_metric import weighted_terminal_certificate
from check_mixed_interval_signed_tree import verify_mixed_tree
from test_complex_node_weighted_realification import fixture,ri,ci


def diag(a,b):
    return [[ri(a),ri(0)],[ri(0),ri(b)]]


def zero_node():
    return {"input":diag(0,0),"base":diag(0,0),"pivots":[],
            "pivot_value":[ri(0),ri(0)],"weight":[ri(1),ri(1)],
            "radius":[ri(0),ri(0)],"positive_columns":[],"negative_columns":[]}


def tree():
    return {"n":2,"bad_dimension":0,
            "nodes":[{"id":"root","parent":None,"kind":"real","front":diag(0,0),"local":zero_node()},
                     {"id":"child","parent":"root","kind":"complex","front":diag(0,0),"local":fixture()}],
            "leaves":[{"id":"leaf","node":"child","form":diag("3/2","3/2")}]}


class MixedTests(unittest.TestCase):
    def test_full_mixed(self):
        r=verify_mixed_tree(tree(),F(1,2),[[],[]])
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertEqual(r["slack_lower"],[2,2])
        self.assertEqual(r["negative_column_count"],2)
        self.assertFalse(r["legacy_column_count_pass"])
        self.assertFalse(r["actual_IsState_verified"])
        self.assertEqual(r["Q_lower_metric"],[[1,0],[0,1]])
        self.assertEqual(r["lower_form"],r["total_form"])

    def test_nonpoint_tree(self):
        d=tree()
        c=d["nodes"][1]["local"]
        c["input"]=[[ci("1/2")]]
        c["factor"]=[2,3]
        c["negative_columns"]=[[[["1/2","3/5"],ri(0)]]]
        c["radius"]=[ri("1/4")]
        r=verify_mixed_tree(d,F(3,4),[[],[]])
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertEqual(r["slack_lower"],[F(3,2)]*2)
        self.assertEqual(r["Q_lower_metric"],[[F(3,8),0],[0,F(3,8)]])
        self.assertEqual(r["node_receipts"]["child"]["row_cost_upper"],[F(1,4)])

    def test_gauge_and_free_metric(self):
        d=tree()
        # Real replacement with a genuine exact gauge coordinate 0.
        c=zero_node()
        c.update(input=diag(0,2),pivots=[0,1],pivot_value=[ri(1),ri(2)],
                 negative_columns=[[ri(1),ri(0)]])
        d["nodes"][1].update(kind="real",local=c)
        d["leaves"][0]["form"]=diag(0,2)
        r=verify_mixed_tree(d,F(1,2),[[],[]],gauge=[0])
        self.assertEqual(r["retained_slaved_indices"],[1])
        self.assertEqual(r["Q_lower_metric"],[[1]])
        self.assertEqual(r["lower_form"][0],[ZERO,ZERO])
        with self.assertRaisesRegex(ValueError,"gauge independence"):
            verify_mixed_tree(tree(),F(1,2),[[],[]],gauge=[0])
        # One free coordinate and a nontrivial slaved graph.
        d=tree()
        d["bad_dimension"]=1
        r=verify_mixed_tree(d,F(1,2),[[F(1,2)]])
        self.assertEqual(r["Q_lower_metric"],[[F(4,5)]])

    def test_real_parity(self):
        rng=Random(596)
        for _ in range(32):
            d=[F(2),F(3),F(4)]
            Y=[[(a,a) for a in (F(rng.randint(-2,2),3),F(rng.randint(-2,2),3))]
               for _ in d]
            L=[[F(rng.randint(-2,2),3)] for _ in range(2)]
            a=terminal_certificate(d,Y,F(3,4),L)
            b=weighted_terminal_certificate(d,Y,[(1,1)]*2,F(3,4),L)
            self.assertEqual(a,b)

    def test_reject_tree_mutations(self):
        cases=[]
        d=tree();d["leaves"][0]["form"]=diag(1,1);cases.append(d)
        d=tree();d["nodes"][1]["front"]=diag(1,1);cases.append(d)
        d=tree();d["nodes"][0]["front"]=diag(-1,0);cases.append(d)
        d=tree();d["nodes"][1]["parent"]="absent";cases.append(d)
        d=tree();d["nodes"][1]["parent"]="child";cases.append(d)
        d=tree();d["leaves"].append(copy.deepcopy(d["leaves"][0]));cases.append(d)
        d=tree();d["nodes"][1]["local"]["factor"]=[0,0];cases.append(d)
        for d in cases:
            with self.assertRaises(ValueError):
                verify_mixed_tree(d,F(1,2),[[],[]])

    def test_all_gauge_input_validation(self):
        with self.assertRaises(ValueError):
            weighted_terminal_certificate([1], [[(1,1)]], [(-1,0)],1,[[]],gauge=[0])

if __name__=="__main__":
    unittest.main()
