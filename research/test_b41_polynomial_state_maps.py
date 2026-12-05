from copy import deepcopy
from fractions import Fraction as F
import unittest

from b41_polynomial_state_maps import SCHEMA, verify, parse_map, pullback
from b41_parametric_signed_tree import parse_matrix
from test_b41_parametric_signed_tree import fixture, node


def state(a,b,M,L=()):
    return dict(a=a,b=b,form_terms=[list(t) for t in M],
                L_terms=[list(t) for t in L])


def wrap(initial,tree,steps=(),q=None,cells=256):
    return dict(schema=SCHEMA,initial=initial,steps=list(steps),
                model_q_terms=q,tree=tree,max_depth=3,max_cells=cells)


def step(s,A,B=(),C=()):
    return dict(s,state_map_terms=[list(t) for t in A],
                free_from_initial_terms=[list(t) for t in B],
                free_from_new_terms=[list(t) for t in C])


class TestPolynomialState(unittest.TestCase):
    def test_parametric_free_lift_and_cancellation(self):
        old=[(0,0,0,0,"1"),(0,1,1,0,"1"),(1,1,0,0,"-1")]
        new=[(0,0,0,0,"1"),(0,0,2,0,"1"),(1,1,0,0,"-1")]
        s=step(state(1,1,new),[(0,0,0,0,"1")],[(0,0,1,0,"1")],
               [(0,0,0,0,"1")])
        d=wrap(state(1,1,old),fixture(1,1,[node(None,front=new,leaf=new)],
                                     threshold="1/2"),[s],
               [[0,0,0,0,"1"],[0,0,2,0,"1"]])
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertTrue(r["finite_dimensional_model_nonnegative_verified"])
        self.assertEqual(r["conditional_lower_metric_terms"],[[0,0,0,0,"1/2"]])
        self.assertFalse(r["actual_PDE_IsState_verified"])
        s["free_from_initial_terms"]=[]
        self.assertEqual(verify(d)["reason"],"state-step-not-certified")

    def test_parameter_state_map(self):
        t=[(0,0,0,0,"1"),(1,1,0,0,"-1")]
        s=step(state(1,1,t),[(0,0,1,0,"1")],C=[(0,0,0,0,"1")])
        d=wrap(state(1,1,t),fixture(1,1,[node(None,front=t,leaf=t)],
                                  threshold="1/2"),[s],[[0,0,0,0,"1"]])
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["final_state_map_terms"],[[0,0,1,0,"1"]])
        self.assertEqual(r["conditional_lower_metric_terms"],[[0,0,2,0,"1/2"]])

    def test_variable_free_map_metric(self):
        t=[(0,0,0,0,"1"),(1,1,0,0,"-2")]
        d=wrap(state(1,1,t,[(0,0,1,0,"1")]),
               fixture(1,1,[node(None,front=t,leaf=t)],threshold="1/2"),
               q=[[0,0,0,0,"2"]])
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["free_map_frobenius_squared_bound"],"1")
        self.assertEqual(r["metric_scale"],"1/4")
        self.assertEqual(r["conditional_lower_metric_terms"],[[0,0,0,0,"1/4"]])
        d["model_q_terms"][0][-1]="1"
        self.assertEqual(verify(d)["reason"],"initial-model-not-certified")

    def test_composed_maps(self):
        t=[(0,0,0,0,"1")]
        s=step(state(1,0,t),[(0,0,1,0,"1")])
        d=wrap(state(1,0,t),fixture(1,0,[node(None,front=t,leaf=t)],
                                  threshold="1/2"),[s,s],[[0,0,0,0,"1"]])
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["final_state_map_terms"],[[0,0,2,0,"1"]])
        self.assertEqual(r["conditional_lower_metric_terms"],[[0,0,4,0,"1/2"]])

    def test_comparison_cap_and_malformed_maps(self):
        t=[(i,i,0,0,"1" if i<2 else "-1") for i in range(4)]
        s=step(state(2,2,t),[(0,0,2,0,"1"),(1,1,0,0,"1")],
               C=[(0,0,0,0,"1"),(1,1,0,0,"1")])
        d=wrap(state(2,2,t),fixture(2,2,[node(None,front=t,leaf=t)]),[s])
        r=verify(d)
        self.assertEqual(r["comparison_status"],"COMPARISON_CAP")
        self.assertFalse(r["conditional_terminal_nonnegative"])
        s["state_map_terms"] += [[1,1,0,0,"1"]]
        with self.assertRaises(ValueError):
            verify(d)

    def test_gauge_and_binding(self):
        t=[(1,1,0,0,"-1")]
        d=wrap(state(1,1,t,[(0,0,1,0,"1")]),
               fixture(1,1,[node(None,front=t,leaf=t)],gauge=[0]),q=[])
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["conditional_lower_metric_terms"],[])
        self.assertFalse(r["strict_if_nonzero_retained_final_state"])
        d["tree"]["nodes"][0]["leaf_terms"][0][-1]="0"
        self.assertEqual(verify(d)["reason"],"state-to-tree-not-certified")
        d["max_cells"]=1
        self.assertEqual(verify(d)["comparison_status"],"CELL_CAP")

    def test_exact_polynomial_pullback(self):
        M=parse_matrix(2,[[0,1,0,0,"2"],[1,1,0,0,"-1"]])
        P=parse_map(2,1,[[0,0,1,0,"1"],[1,0,0,1,"1"]])
        self.assertEqual(pullback(M,P),{(0,0):{(1,1):F(4),(0,2):F(-1)}})

if __name__=="__main__":
    unittest.main()
