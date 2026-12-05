from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import unittest
from check_b39_b40_b41_interval_tree import verify_tree


def diag(a):
    return [[x if i==j else 0 for j,x in enumerate(a)]
            for i in range(len(a))]


def node(name,parent,pivots,h,base,front,p,r,s,ie=None,fe=None):
    n=len(p)
    return {"id":name,"parent":parent,"pivots":pivots,"front":front,
            "approx_input":h,"base":base,
            "input_error":diag([0]*n) if ie is None else ie,
            "front_error":diag([0]*n) if fe is None else fe,
            "pivot_value":p,"radius":r,"slack":s,"weight":[1]*n,
            "positive_columns":[]}


def neg(name,owner,parts,kind="real"):
    return {"id":name,"node":owner,"kind":kind,"parts":parts}


def point_fixture():
    z=diag([0,0,0]); h=diag([0,"9/25","9/25"])
    return {"n":3,"bad_dimension":1,
            "nodes":[node("r",None,[0,1,2],h,z,z,[1]*3,[0]*3,[1]*3)],
            "leaves":[{"id":"leaf","node":"r","form":h}],
            "negative_columns":[neg("a","r",[[1,0,0]]),
                                neg("b","r",[[0,"4/5",0]]),
                                neg("c","r",[[0,0,"4/5"]])]}


def tree_fixture():
    z=diag([0,0]); front=diag([0,3]); h=diag([-1,3])
    return {"n":2,"bad_dimension":1,
            "nodes":[node("c","r",[0],h,front,front,[3,0],[0,0],[3,0]),
                     node("r",None,[1],front,z,z,[0,3],[0,0],[0,3])],
            "leaves":[{"id":"leaf","node":"c","form":h}],
            "negative_columns":[neg("a","c",[[2,0],[0,0]],"complex")]}


def interval_fixture():
    z=diag([0,0]); h=diag([2,3])
    return {"n":2,"bad_dimension":1,
            "nodes":[node("r",None,[0,1],h,z,z,[3,3],["1/4"]*2,["11/4"]*2,
                          ie=diag(["1/20"]*2))],
            "leaves":[{"id":"leaf","node":"r",
                       "form":diag([["39/20","41/20"],["59/20","61/20"]])}],
            "negative_columns":[neg("a","r",[[[1,"21/20"],0],[0,0]],"complex")]}


def run(data,selected=(0,)):
    return verify_tree(data,expected_leaf_ids=["leaf"],
                       expected_negative_ids=[c["id"] for c in data["negative_columns"]],
                       selected=selected)


class Tests(unittest.TestCase):
    def test_strict_more_columns_than_budget(self):
        r=run(point_fixture())
        self.assertTrue(r["local_bounds_verified"] and r["positive_index_certified"])
        self.assertFalse(r["upstream_mapping_verified"])
        self.assertEqual(r["D"],[F(1)]*3)
        self.assertEqual(r["real_negative_columns"],3)
        self.assertEqual(r["positive_dimension_lower"],2)
        self.assertEqual(r["metric_margin_lower"],F(9,25))

    def test_tree_cancellation_and_complex_multiplicity(self):
        r=run(tree_fixture())
        self.assertEqual(r["D"],[F(3),F(3)])
        self.assertEqual(r["real_negative_columns"],2)
        self.assertTrue(r["positive_index_certified"])
        self.assertEqual(r["metric_margin_lower"],1)

    def test_column_count_case(self):
        f=tree_fixture()
        f["negative_columns"][0]["kind"]="real"
        f["negative_columns"][0]["parts"]=[[2,0]]
        r=run(f,())
        self.assertEqual(r["method"],"column_count")
        self.assertEqual(r["metric_margin_lower"],1)

    def test_interval_and_independent_global_bound(self):
        f=interval_fixture()
        r=run(f)
        self.assertTrue(r["positive_index_certified"])
        self.assertEqual(r["D"],[F(11,4)]*2)
        self.assertEqual(r["local"]["r"]["b40_costs"][0],F(61,400))
        for a,b,y in product((F(39,20),F(41,20)),(F(59,20),F(61,20)),
                             (F(1),F(21,20))):
            self.assertGreaterEqual(a-r["D"][0]+y*y,0)
            self.assertGreaterEqual(b-r["D"][1],0)

    def test_local_b39_b40_failures(self):
        f=interval_fixture()
        f["nodes"][0]["input_error"]=diag([0,0])
        with self.assertRaisesRegex(ValueError,"B.39"):
            run(f)
        f=interval_fixture()
        f["nodes"][0]["radius"]=["1/10","1/4"]
        f["nodes"][0]["slack"]=["11/4","11/4"]
        with self.assertRaisesRegex(ValueError,"B.40"):
            run(f)

    def test_bad_root_and_missing_pivot(self):
        f=point_fixture()
        f["nodes"][0]["front"]=diag([-1,0,0])
        with self.assertRaisesRegex(ValueError,"root PSD"):
            run(f)
        f=tree_fixture()
        f["nodes"][1]["pivots"]=[]
        f["nodes"][1]["base"]=diag([0,3])
        f["nodes"][1]["front"]=diag([0,3])
        with self.assertRaisesRegex(ValueError,"missing pivot"):
            run(f)

    def test_inventory_and_duplicate_ids(self):
        f=tree_fixture()
        with self.assertRaisesRegex(ValueError,"inventory"):
            verify_tree(f,expected_leaf_ids=["leaf","missing"],
                        expected_negative_ids=["a"],selected=[0])
        f["leaves"].append(deepcopy(f["leaves"][0]))
        with self.assertRaisesRegex(ValueError,"duplicate leaf"):
            run(f)

    def test_malformed_column_and_graph(self):
        f=tree_fixture()
        f["negative_columns"][0]["parts"]=[[2,0]]
        with self.assertRaisesRegex(ValueError,"realification"):
            run(f)
        f=tree_fixture()
        f["nodes"][0]["parent"]="c"
        with self.assertRaisesRegex(ValueError,"cycle"):
            run(f)

    def test_inconclusive_spectral_not_local_failure(self):
        f=point_fixture()
        f["negative_columns"][1]["parts"]=[[0,1,0]]
        f["nodes"][0]["approx_input"]=diag([0,0,"9/25"])
        f["leaves"][0]["form"]=diag([0,0,"9/25"])
        r=run(f)
        self.assertTrue(r["local_bounds_verified"])
        self.assertFalse(r["positive_index_certified"])
        self.assertIsNone(r["metric_margin_lower"])

    def test_reject_unbounded_exponent_before_fraction_conversion(self):
        f=point_fixture()
        f["nodes"][0]["weight"][0]="1e99999999999999999999999999999"
        with self.assertRaisesRegex(ValueError,"invalid rational token"):
            run(f)

    def test_reject_float_input_and_wrong_budget(self):
        f=point_fixture()
        f["nodes"][0]["weight"][0]=1.0
        with self.assertRaises(ValueError):
            run(f)
        with self.assertRaisesRegex(ValueError,"budget"):
            run(point_fixture(),())


if __name__=="__main__":
    unittest.main()
