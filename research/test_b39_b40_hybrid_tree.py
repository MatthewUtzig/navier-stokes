from fractions import Fraction as F
from copy import deepcopy
import unittest
from check_b39_b40_b41_interval_tree import verify_tree
from test_b39_b40_b41_interval_tree import node,diag,neg
from test_b39_b40_complex_node import fixture,cdiag


def hybrid():
    c=fixture()
    child={"id":"c","parent":"r","pivots":[0,1],"front":diag([0]*3),
           "slack":[8,8,0],"weight":[1]*3,"complex_witness":c,
           "projected_column_ids":["re","im"]}
    h=diag([0,0,1])
    root=node("r",None,[2],h,diag([0]*3),diag([0]*3),
              [0,0,1],[0]*3,[0,0,1])
    return {"n":3,"bad_dimension":0,"nodes":[child,root],
            "leaves":[{"id":"complex-leaf","node":"c","form":diag([4,4,0])},
                      {"id":"real-leaf","node":"r","form":h}],
            "negative_columns":[]}


def run(f,ids=("re","im"),selected=(),retain=False):
    return verify_tree(f,expected_leaf_ids=["complex-leaf","real-leaf"],
                       expected_negative_ids=list(ids),selected=selected,
                       retain_gains=retain)


class Tests(unittest.TestCase):
    def test_mixed_spectral_receipt_with_literal_count_false(self):
        r=run(hybrid())
        self.assertTrue(r["hybrid_complex_nodes"])
        self.assertTrue(r["reference_projection_injection_verified"])
        self.assertFalse(r["upstream_column_equality_verified"])
        self.assertFalse(r["literal_column_count_condition"])
        self.assertTrue(r["positive_index_certified"])
        self.assertEqual(r["positive_dimension_lower"],3)
        self.assertEqual(r["metric_margin_lower"],F(1,2))
        self.assertEqual(r["D"],[8,8,1])
        self.assertEqual(r["Y_lo"],[[2,0],[0,-2],[0,0]])
        self.assertEqual(r["Y_hi"],r["Y_lo"])
        self.assertEqual(r["real_column_order"],
                         [{"id":"re","node":"c","part":"projected"},
                          {"id":"im","node":"c","part":"projected"}])
        self.assertEqual(r["local"]["c"]["projected_column_ids"],["re","im"])

    def test_literal_count_and_rank_case(self):
        f=hybrid(); f["bad_dimension"]=2
        r=run(f)
        self.assertTrue(r["literal_column_count_condition"])
        self.assertEqual(r["method"],"column_count")
        self.assertEqual(r["metric_margin_lower"],1)
        self.assertEqual(r["positive_dimension_lower"],1)

    def test_extra_global_negative_column_not_source_residual(self):
        f=hybrid(); f["bad_dimension"]=1
        f["negative_columns"]=[neg("extra","c",[[0,0,10]])]
        r=run(f,ids=("re","im","extra"),selected=[0])
        self.assertTrue(r["positive_index_certified"])
        self.assertEqual(r["real_negative_columns"],3)
        self.assertEqual(r["Y_lo"],[[0,2,0],[0,0,-2],[10,0,0]])
        self.assertEqual(r["real_column_order"][0]["id"],"extra")
        self.assertEqual(r["local"]["c"]["extra_real_negative_columns"],1)
        self.assertEqual(r["local"]["c"]["b40_costs"],[0])

    def test_projected_positive_gram_retained(self):
        f=hybrid()
        c=f["nodes"][0]["complex_witness"]
        c["positive_columns"]=[[(1,0)]]
        c["input"]=cdiag([2])
        f["leaves"][0]["form"]=diag([8,8,0])
        r=run(f,retain=True)
        self.assertTrue(r["positive_index_certified"])
        self.assertEqual(r["retained_gram_nodes"],["c"])
        self.assertEqual(r["G"],diag([12,12,1]))
        self.assertEqual(r["metric_margin_lower"],F(2,3))
        self.assertEqual(run(f)["metric_margin_lower"],F(1,2))

    def test_duplicate_and_missing_projected_ids(self):
        f=hybrid(); f["nodes"][0]["projected_column_ids"]=["re","re"]
        with self.assertRaisesRegex(ValueError,"duplicate projected"):
            run(f)
        f=hybrid(); f["nodes"][0]["projected_column_ids"]=["re"]
        with self.assertRaisesRegex(ValueError,"multiplicity"):
            run(f)
        f=hybrid(); f["negative_columns"]=[neg("re","r",[[0,0,1]])]
        with self.assertRaisesRegex(ValueError,"duplicate column"):
            run(f)
        with self.assertRaisesRegex(ValueError,"inventory"):
            run(hybrid(),ids=("re","im","missing"))

    def test_zero_projected_copy_preserved(self):
        f=hybrid(); c=f["nodes"][0]["complex_witness"]
        c["coords"]=[{"real":0,"imag":None,"sign":1}]
        f["nodes"][0]["pivots"]=[0]
        f["nodes"][0]["slack"]=[8,0,0]
        f["leaves"][0]["form"]=diag([4,0,0])
        h=diag([0,1,1])
        f["nodes"][1]=node("r",None,[1,2],h,diag([0]*3),diag([0]*3),
                            [0,1,1],[0]*3,[0,1,1])
        f["leaves"][1]["form"]=h
        r=run(f)
        self.assertEqual(r["real_negative_columns"],2)
        self.assertEqual([row[1] for row in r["Y_lo"]],[0,0,0])
        self.assertTrue(r["positive_index_certified"])

    def test_global_columns_individually_real_in_hybrid(self):
        f=hybrid()
        f["negative_columns"]=[neg("extra","r",[[0,0,1],[0,0,0]],"complex")]
        with self.assertRaisesRegex(ValueError,"individual real IDs"):
            run(f,ids=("re","im","extra"))

    def test_local_complex_failure_not_accepted(self):
        f=hybrid()
        f["nodes"][0]["complex_witness"]["pivot_value"]=[3]
        with self.assertRaisesRegex(ValueError,"B.40"):
            run(f)
        f=hybrid()
        f["leaves"][0]["form"]=diag([3,3,0])
        with self.assertRaisesRegex(ValueError,"B.39"):
            run(f)


if __name__=="__main__":
    unittest.main()
