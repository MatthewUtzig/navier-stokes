"""Exact interval chain regressions and point-realization cross-checks."""
from fractions import Fraction as F
import copy
import unittest
from check_real_interval_signed_tree import verify_interval_tree, robust_psd, matrix
from check_real_signed_tree_inertia_terminal import verify_tree_terminal
from test_real_signed_tree_inertia_terminal import two_node, diagonal_tree, node


def interval_tree(data):
    d=copy.deepcopy(data)
    for v in d["nodes"]:
        for k in ("front","input","base","positive_columns"):
            v[k]=[[[x,x] for x in row] for row in v[k]]
        for k in ("slack","pivot_value","weight","radius"):
            v[k]=[[x,x] for x in v[k]]
    for l in d["leaves"]:
        l["form"]=[[[x,x] for x in row] for row in l["form"]]
    for c in d["negative_columns"]:
        c["vector"]=[[x,x] for x in c["vector"]]
    return d


def point_fixture(s="1/2"):
    z=[[0,0],[0,0]]
    A=[["339/200",0],[0,-7]]
    v=node("r",None,z,A,z,[0,1],[2,2],["7/4","7/4"])
    v["radius"]=["1/4","1/4"]
    return {"n":2,"bad_dimension":1,"nodes":[v],
            "leaves":[{"node":"r","form":A}],
            "negative_columns":[{"node":"r","vector":[s,0]},
                                {"node":"r","vector":[0,3]}]}


def nonpoint():
    d=interval_tree(point_fixture())
    d["negative_columns"][0]["vector"][0]=["1/2","3/5"]
    return d


class IntervalTreeTests(unittest.TestCase):
    def test_nonpoint(self):
        r=verify_interval_tree(nonpoint(),"1/2",[[0]])
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertEqual(r["row_cost_upper"]["r"],["11/200","0"])
        self.assertEqual(r["slack_lower"],["7/4","7/4"])
        self.assertEqual(r["bad_index_upper"],1)
        self.assertEqual(r["Q_lower_metric"],[["7/8"]])
        self.assertFalse(r["legacy_column_count_pass"])
        self.assertFalse(r["actual_IsState_verified"])
        self.assertFalse(r["upstream_mapping_verified"])
        self.assertFalse(r["dispatch_authorized"])

    def test_point_realizations(self):
        r=verify_interval_tree(nonpoint(),"1/2",[[0]])
        for s in ("1/2","11/20","3/5"):
            p=verify_tree_terminal(point_fixture(s),"1/2",[[0]])
            self.assertEqual(p["status"],"reference-only-verified")
            self.assertEqual(p["Q_lower_metric"],r["Q_lower_metric"])
            self.assertTrue(p["root_to_total_psd_verified"])
            self.assertLessEqual(F(p["row_costs"]["r"][0]),F(r["row_cost_upper"]["r"][0]))

    def test_point_two_node_parity(self):
        p=verify_tree_terminal(two_node(),"1/2",[[0]])
        r=verify_interval_tree(interval_tree(two_node()),"1/2",[[0]])
        self.assertEqual(r["Q_lower_metric"],p["Q_lower_metric"])
        self.assertEqual(r["row_cost_upper"],p["row_costs"])

    def test_root_psd(self):
        A=matrix([[[2,2],["1/2","3/2"]],
                  [["1/2","3/2"],[2,2]]],2)
        ok,budget=robust_psd(A)
        self.assertTrue(ok)
        self.assertEqual(budget,[F(1,2),F(1,2)])
        self.assertTrue(robust_psd(matrix([[[1,1],[1,1]],[[1,1],[1,1]]],2))[0])
        self.assertFalse(robust_psd(matrix([[[1,1],[2,2]],[[2,2],[1,1]]],2))[0])

    def test_diagonal_weight_ratio(self):
        d=nonpoint()
        d["nodes"][0]["weight"][0]=[1,100]
        r=verify_interval_tree(d,"1/2",[[0]])
        self.assertEqual(r["row_cost_upper"]["r"],["11/200","0"])

    def test_exact_gauge(self):
        d=diagonal_tree([1,1,1],[["1/2",0,0],[0,1,0],[0,0,3]],1)
        r=verify_interval_tree(interval_tree(d),"1/2",[[0],[4]],gauge=[1])
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertEqual(r["retained_slaved_indices"],[0])
        self.assertEqual(r["Q_lower_metric"],[["1/2"]])
        d=diagonal_tree([1,1,1],[["1/2",0,0],[0,"1/2",0],[0,0,3]],1)
        with self.assertRaisesRegex(ValueError,"gauge independence"):
            verify_interval_tree(interval_tree(d),"1/2",[[0],[4]],gauge=[1])

    def test_inconclusive(self):
        d=diagonal_tree([1,1],[[3,0],[0,3]],1)
        r=verify_interval_tree(interval_tree(d),"1/2",[[0]])
        self.assertEqual(r["status"],"inconclusive")
        self.assertIsNone(r["Q_lower_metric"])

    def test_invalid(self):
        for change in [
            lambda d:d["negative_columns"][0]["vector"].__setitem__(0,["1/2",1]),
            lambda d:d["nodes"][0]["slack"].__setitem__(0,["7/4",2]),
            lambda d:d["nodes"][0]["weight"].__setitem__(0,[0,1]),
            lambda d:d["nodes"][0]["radius"].__setitem__(0,["1/4",0]),
            lambda d:d["nodes"][0]["front"][0].__setitem__(1,[0,1]),
            lambda d:d["leaves"][0].update(node="missing"),
            lambda d:d["negative_columns"][0]["vector"].__setitem__(0,["1e9",1]),
        ]:
            d=nonpoint()
            change(d)
            with self.assertRaises(ValueError):
                verify_interval_tree(d,"1/2",[[0]])


if __name__=="__main__":
    unittest.main(verbosity=2)
