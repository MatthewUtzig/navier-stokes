from copy import deepcopy
from fractions import Fraction as F
import unittest

from b41_parametric_state_chain import SCHEMA, verify, pullback
from b41_parametric_signed_tree import parse_matrix
from test_b41_parametric_signed_tree import fixture, node


def state(a,b,terms,L):
    return dict(a=a,b=b,form_terms=[list(t) for t in terms],L=L)


def wrap(initial,tree,steps=(),q=None,cells=256):
    return dict(schema=SCHEMA,initial=initial,steps=list(steps),
                model_q_terms=q,tree=tree,max_depth=3,max_cells=cells)


def identical():
    t=[(0,0,0,0,"1"),(0,0,1,0,"1"),(1,1,0,0,"-1")]
    s=state(1,1,t,[["0"]])
    s1=dict(deepcopy(s),state_map=[["1"]],free_from_initial=[["0"]],
            free_from_new=[["1"]])
    return wrap(s,fixture(1,1,[node(None,front=t,leaf=t)],threshold="1/2"),
                [s1],q=[[0,0,0,0,"1"],[0,0,1,0,"1"]])


class TestParametricState(unittest.TestCase):
    def test_correlated_exact_cancellation(self):
        d=identical()
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["steps_checked"],1)
        self.assertTrue(r["finite_dimensional_initial_IsState_verified"])
        self.assertTrue(r["finite_dimensional_model_nonnegative_verified"])
        self.assertEqual(r["conditional_initial_Q_lower_metric"],[["1/2"]])
        self.assertFalse(r["actual_PDE_IsState_verified"])
        self.assertFalse(r["full_certificate_verified"])

    def test_assumption_and_binding(self):
        d=identical(); d["model_q_terms"]=None
        r=verify(d)
        self.assertTrue(r["initial_IsState_assumed"])
        self.assertTrue(r["base_state_nonpositive_assumed"])
        self.assertTrue(r["conditional_terminal_nonnegative"])
        self.assertFalse(r["finite_dimensional_model_nonnegative_verified"])
        for field in ("front_terms","leaf_terms"):
            d["tree"]["nodes"][0][field][0][-1]="2"
        self.assertEqual(verify(d)["reason"],"state-to-tree-not-certified")

    def test_reachable_duplicate(self):
        old=[(0,0,0,0,"1")]
        new=[(0,0,0,0,"2"),(0,1,0,0,"-1"),(1,1,0,0,"1")]
        s=state(1,0,old,[[]])
        s1=dict(state(2,0,new,[[],[]]),state_map=[["1"],["1"]],
                free_from_initial=[],free_from_new=[])
        d=wrap(s,fixture(2,0,[node(None,front=new,leaf=new)],threshold="1/4"),
               [s1],q=[[0,0,0,0,"1"]])
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["conditional_initial_Q_lower_metric"],[["1/2"]])
        s1["state_map"][1][0]="0"
        self.assertEqual(verify(d)["reason"],"state-step-not-certified")

    def test_free_quotient_metric_and_model(self):
        t=[(0,0,0,0,"1"),(1,1,0,0,"-5")]
        d=wrap(state(1,1,t,[["2"]]),
               fixture(1,1,[node(None,front=t,leaf=t)],threshold="1/2"),
               q=[[0,0,0,0,"5"]])
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["conditional_initial_Q_lower_metric"],[["1/10"]])
        d["model_q_terms"][0][-1]="4"
        self.assertEqual(verify(d)["reason"],"initial-model-not-certified")

    def test_free_lift(self):
        # Old graph with L=1, M=diag(1,-2); use u_old=xi+u_new.
        # It yields 2 xi^2 - u_new^2 exactly.
        old=[(0,0,0,0,"1"),(1,1,0,0,"-2")]
        new=[(0,0,0,0,"2"),(1,1,0,0,"-1")]
        s=state(1,1,old,[["1"]])
        s1=dict(state(1,1,new,[["0"]]),state_map=[["1"]],
                free_from_initial=[["1"]],free_from_new=[["1"]])
        d=wrap(s,fixture(1,1,[node(None,front=new,leaf=new)]),[s1],
               q=[[0,0,0,0,"2"]])
        self.assertEqual(verify(d)["status"],"CERTIFIED")
        s1["free_from_initial"][0][0]="0"
        self.assertEqual(verify(d)["reason"],"state-step-not-certified")

    def test_gauge_and_limits(self):
        t=[(1,1,0,0,"-1")]
        d=wrap(state(1,1,t,[["2"]]),
               fixture(1,1,[node(None,front=t,leaf=t)],gauge=[0]),q=[])
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["conditional_initial_Q_lower_metric"],[["0"]])
        self.assertFalse(r["strict_if_nonzero_retained_final_state"])
        d=identical(); d["max_cells"]=1
        self.assertNotEqual(verify(d)["status"],"CERTIFIED")
        d=identical(); d["steps"][0]["state_map"]=[["1","2"]]
        with self.assertRaises(ValueError):
            verify(d)

    def test_pullback_signed_cross_terms(self):
        M=parse_matrix(2,[[0,1,1,0,"3"],[1,1,0,0,"-1"]])
        P=[[F(1),F(2)],[F(-1),F(1)]]
        R=pullback(M,P)
        self.assertEqual(R[0,0],{(1,0):F(-6),(0,0):F(-1)})
        self.assertEqual(R[0,1],{(1,0):F(-3),(0,0):F(1)})
        self.assertEqual(R[1,1],{(1,0):F(12),(0,0):F(-1)})

if __name__=="__main__":
    unittest.main()
