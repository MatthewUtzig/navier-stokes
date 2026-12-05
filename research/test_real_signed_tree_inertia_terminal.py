"""Synthetic real-point tree to inertia-terminal integration regressions."""
from fractions import Fraction as F
import copy
import unittest
from check_real_signed_tree import verify, assemble_real_point_tree
from check_real_signed_tree_inertia_terminal import verify_tree_terminal


def node(ident,parent,front,inp,base,piv,delta,slack):
    n=len(delta)
    return {"id":ident,"parent":parent,"front":copy.deepcopy(front),
            "input":copy.deepcopy(inp),"base":copy.deepcopy(base),
            "pivots":piv,"pivot_value":delta,"slack":slack,
            "weight":[1]*n,"radius":[0]*n,"positive_columns":[]}


def two_node():
    z=[[0,0],[0,0]]
    child=[[0,0],[0,-8]]
    leaf=[["3/4",0],[0,-8]]
    return {"n":2,"bad_dimension":1,
            "nodes":[node("c","r",child,leaf,child,[0],[1,0],[1,0]),
                     node("r",None,z,child,z,[1],[0,1],[0,1])],
            "leaves":[{"node":"c","form":leaf}],
            "negative_columns":[{"node":"c","vector":["1/2",0]},
                                {"node":"r","vector":[0,3]}]}


def diagonal_tree(gains,columns,b):
    n=len(gains)
    z=[[0]*n for _ in range(n)]
    H=[[str((F(gains[i]) if i==j else F(0))-
            sum((F(c[i])*F(c[j]) for c in columns),F(0)))
        for j in range(n)] for i in range(n)]
    return {"n":n,"bad_dimension":b,
            "nodes":[node("r",None,z,H,z,list(range(n)),gains,gains)],
            "leaves":[{"node":"r","form":H}],
            "negative_columns":[{"node":"r","vector":c} for c in columns]}


class TreeTerminalTests(unittest.TestCase):
    def test_legacy_vs_inertia(self):
        f=two_node()
        with self.assertRaisesRegex(ValueError,"column count"):
            verify(f)
        r=verify_tree_terminal(f,"1/2",[[0]])
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertFalse(r["legacy_column_count_pass"])
        self.assertTrue(r["root_to_total_psd_verified"])
        self.assertTrue(r["local_real_point_conditions_verified"])
        self.assertEqual(r["root_form"],[["3/4","0"],["0","-8"]])
        self.assertEqual(r["total_form"],r["root_form"])
        self.assertEqual(r["Q_lower_metric"],[["1/2"]])
        self.assertFalse(r["actual_IsState_verified"])
        self.assertFalse(r["upstream_mapping_verified"])
        self.assertFalse(r["dispatch_authorized"])

    def test_gauge_exact(self):
        f=diagonal_tree([1,1,1],[["1/2",0,0],[0,1,0],[0,0,3]],1)
        r=verify_tree_terminal(f,"1/2",[[0],[7]],gauge=[1])
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertEqual(r["retained_slaved_indices"],[0])
        self.assertEqual(r["Q_lower_metric"],[["1/2"]])
        g=diagonal_tree([1,1,1],[["1/2",0,0],[0,"1/2",0],[0,0,3]],1)
        with self.assertRaisesRegex(ValueError,"gauge independence"):
            verify_tree_terminal(g,"1/2",[[0],[7]],gauge=[1])

    def test_root_independent_total_not(self):
        f=diagonal_tree([1,1,1],[["1/2",0,0],[0,1,0],[0,0,3]],1)
        # Add a positive column in the gauge direction and its exact
        # contribution to the leaf/input. Root remains independent.
        f["nodes"][0]["positive_columns"]=[[0,1,0]]
        f["nodes"][0]["input"][1][1]="1"
        f["leaves"][0]["form"][1][1]="1"
        r=verify_tree_terminal(f,"1/2",[[0],[0]],gauge=[1])
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertEqual(r["root_form"][1][1],"0")
        self.assertEqual(r["total_form"][1][1],"1")

    def test_inconclusive(self):
        f=diagonal_tree([1,1],[[3,0],[0,3]],1)
        r=verify_tree_terminal(f,"1/2",[[0]])
        self.assertEqual(r["status"],"inconclusive")
        self.assertTrue(r["local_real_point_conditions_verified"])
        self.assertIsNone(r["Q_lower_metric"])

    def test_duplicate_columns_preserved(self):
        f=diagonal_tree([1,1],[["1/2",0],["1/2",0],[0,3]],1)
        a=assemble_real_point_tree(f)
        self.assertEqual(len(a["global_columns"]),3)
        self.assertEqual(a["root_form"][0][0],F(1,2))
        r=verify_tree_terminal(f,"3/4",[[0]])
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertEqual(r["negative_column_count"],3)

    def test_local_rejections(self):
        for change in [
            lambda f:f["leaves"][0]["form"][0].__setitem__(0,"1/2"),
            lambda f:f["negative_columns"].pop(),
            lambda f:f["nodes"][0].update(parent="c"),
            lambda f:f["nodes"][0]["slack"].__setitem__(0,2),
        ]:
            f=two_node()
            change(f)
            with self.assertRaises(ValueError):
                verify_tree_terminal(f,"1/2",[[0]])

    def test_state_dimension_and_gauge_rejections(self):
        for L,E in [([],[]),([[0]],[1]),([[0]],[0,0]),([[0]],[True])]:
            with self.assertRaises(ValueError):
                verify_tree_terminal(two_node(),"1/2",L,E)


if __name__=="__main__":
    unittest.main(verbosity=2)
