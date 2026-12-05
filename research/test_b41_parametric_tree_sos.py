"""Regression tests for exact local weighted square witnesses."""
from copy import deepcopy
import unittest

from b41_parametric_signed_tree import verify as verify_tree
from b41_parametric_tree_sos import SCHEMA, verify
from test_b41_parametric_signed_tree import node, fixture, example


def singular():
    front=[(0,0,0,0,"1"),(1,1,0,0,"-1")]
    leaf=[(0,0,0,0,"10/9"),(0,0,1,0,"-2/3"),
          (0,0,2,0,"1"),(1,1,0,0,"-1")]
    return fixture(1,1,[node(None,front=front,leaf=leaf)])


def wrapper(tree, local):
    return dict(schema=SCHEMA,tree=tree,local_squares=local)


def factor(weight="1"):
    return dict(weight=weight,vector_terms=[[0,0,0,"-1/3"],[0,1,0,"1"]])


class TestLocalSquares(unittest.TestCase):
    def test_nondyadic_zero(self):
        d=singular()
        self.assertEqual(verify_tree(d)["status"],"INCONCLUSIVE")
        r=verify(wrapper(d,[[factor()]]))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertTrue(r["local_sos_verified"])
        self.assertEqual(r["local_sos_factor_count"],1)
        self.assertFalse(r["full_certificate_verified"])
        self.assertFalse(r["state_hypotheses_verified"])

    def test_over_subtraction(self):
        r=verify(wrapper(singular(),[[factor("2")]]))
        self.assertEqual(r["reason"],"local-node-not-certified")
        self.assertFalse(r["local_sos_verified"])
        self.assertEqual(r["local_status"],"COUNTEREXAMPLE")

    def test_off_diagonal_square(self):
        front=[(0,0,0,0,"1"),(1,1,0,0,"-1")]
        leaf=[(0,0,0,0,"1"),(0,0,2,0,"3"),(0,1,1,1,"-3"),
              (1,1,0,0,"-1"),(1,1,0,2,"3")]
        d=fixture(1,1,[node(None,front=front,leaf=leaf)])
        f=dict(weight="3",vector_terms=[[0,1,0,"1"],[1,0,1,"-1"]])
        self.assertEqual(verify(wrapper(d,[[f]]))["status"],"CERTIFIED")
        f["vector_terms"][1][-1]="1"
        self.assertEqual(verify(wrapper(d,[[f]]))["reason"],
                         "local-node-not-certified")

    def test_no_witness_same_result(self):
        d=example()
        baseline=verify_tree(d)
        r=verify(wrapper(d,[[],[]]))
        for k,v in baseline.items():
            self.assertEqual(r[k],v)

    def test_root_not_replaced_by_local_squares(self):
        d=singular(); d["threshold"]="1"
        r=verify(wrapper(d,[[factor()]]))
        self.assertTrue(r["local_sos_verified"])
        self.assertEqual(r["reason"],"root-index-not-certified")
        self.assertFalse(r["conditional_terminal_nonnegative"])

    def test_invalid_witnesses(self):
        for w in ["0","-1"]:
            with self.assertRaises(ValueError):
                verify(wrapper(singular(),[[factor(w)]]))
        for witnesses in ([],[[],[]],[[factor()]*5]):
            with self.assertRaises(ValueError):
                verify(wrapper(singular(),witnesses))
        for terms in ([],[[0,2,0,"1"]],[[0,0,0,"1"],[0,0,0,"2"]]):
            f=factor(); f["vector_terms"]=terms
            with self.assertRaises(ValueError):
                verify(wrapper(singular(),[[f]]))

if __name__=="__main__":
    unittest.main()
