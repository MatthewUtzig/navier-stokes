from fractions import Fraction as F
from random import Random
import unittest
from check_b41_local_gram_compression import (compress_point_gram,
    verify_local_count_compression,verify_source_shaped_count_compression)
from test_b39_b40_b41_interval_tree import node,diag,neg
from test_b39_b40_hybrid_tree import hybrid


def point():
    h=diag([1,3]); z=diag([0,0])
    return {"n":2,"bad_dimension":1,
            "nodes":[node("r",None,[0,1],h,z,z,[3,3],[0,0],[3,3])],
            "leaves":[{"id":"l","node":"r","form":h}],
            "negative_columns":[neg("a","r",[[1,0]]),neg("b","r",[[1,0]])]}


def run(t,ids=("a","b"),leaves=("l",)):
    return verify_local_count_compression(t,expected_leaf_ids=list(leaves),
                                         expected_negative_ids=list(ids))


def rank(cols,n):
    a=[list(map(F,v)) for v in cols]; r=0
    for j in range(n):
        p=next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None:
            continue
        a[p],a[r]=a[r],a[p]
        a[r]=[x/a[r][j] for x in a[r]]
        for i in range(r+1,len(a)):
            a[i]=[x-a[i][j]*y for x,y in zip(a[i],a[r])]
        r+=1
    return r


class Tests(unittest.TestCase):
    def test_irrational_exact_algebraic_compression(self):
        r=run(point())
        self.assertFalse(r["original_literal_count_condition"])
        self.assertTrue(r["candidate_literal_count_condition"])
        self.assertEqual(r["candidate_real_negative_count"],1)
        self.assertEqual(r["candidate_D_metric_margin"],1)
        self.assertEqual(r["node_receipts"]["r"]["factors"],
                         [{"rational_vector":[1,0],"radicand":2}])
        self.assertFalse(r["formal_replay_verified"])

    def test_no_cross_node_gram_mixing(self):
        t=point(); z=diag([0,0]); a=diag([2,0]); b=diag([-1,3])
        t["nodes"]=[node("c","r",[0],a,z,z,[3,0],[0,0],[3,0]),
                    node("r",None,[1],b,z,z,[0,3],[0,0],[0,3])]
        t["leaves"]=[{"id":"l","node":"c","form":a},{"id":"m","node":"r","form":b}]
        t["negative_columns"][0]["node"]="c"
        r=run(t,leaves=("l","m"))
        self.assertEqual(r["candidate_real_negative_count"],2)
        self.assertFalse(r["candidate_literal_count_condition"])

    def test_uncertain_columns_are_not_compressed_from_centers(self):
        t=point(); t["bad_dimension"]=0
        h=diag([2,3])
        t["nodes"][0]=node("r",None,[0,1],h,diag([0,0]),diag([0,0]),
                          [3,3],["1/4"]*2,["11/4"]*2)
        t["leaves"][0]["form"]=h
        t["negative_columns"]=[neg("a","r",[[[1,"11/10"],0]])]
        r=run(t,ids=("a",))
        self.assertEqual(r["node_receipts"]["r"]["kind"],"uncertain_columns_unchanged")
        self.assertEqual(r["candidate_real_negative_count"],1)
        self.assertFalse(r["candidate_literal_count_condition"])

    def test_all_zero_columns_compress_to_zero(self):
        t=point(); t["bad_dimension"]=0
        t["nodes"][0]["approx_input"]=t["leaves"][0]["form"]=diag([3,3])
        for c in t["negative_columns"]:
            c["parts"]=[[0,0]]
        r=run(t)
        self.assertEqual(r["candidate_real_negative_count"],0)
        self.assertTrue(r["candidate_literal_count_condition"])
        self.assertEqual(r["candidate_positive_dimension_lower"],2)

    def test_complex_projection_injection_preserved_extra_removed(self):
        t=hybrid(); t["bad_dimension"]=2
        t["negative_columns"]=[neg("extra","c",[[0,0,10]])]
        r=run(t,ids=("re","im","extra"),leaves=("complex-leaf","real-leaf"))
        self.assertFalse(r["original_literal_count_condition"])
        self.assertTrue(r["candidate_literal_count_condition"])
        self.assertEqual(r["candidate_real_negative_count"],2)
        self.assertEqual(r["node_receipts"]["c"]["preserved_projected_ids"],["re","im"])
        self.assertEqual(r["node_receipts"]["c"]["removed_extra_entry_ids"],["extra"])

    def test_source_shaped_candidate(self):
        t=hybrid(); t["bad_dimension"]=2; del t["leaves"]
        t["negative_columns"]=[neg("extra","c",[[0,0,10]])]
        s={"global":{"node":"r","form":diag([0,0,1])},
           "cells":[{"id":"K","parts":["a"],"part_of":["a"],"piece_nodes":[["c"]],
                     "embed":[[(1,0),(0,1),(0,0)]],"form":[[(4,0)]]}],
           "null_pairs":[],"credits":[]}
        r=verify_source_shaped_count_compression(t,s,expected_cells={"K":["a"]},
             expected_null_pairs=[],expected_credits=[],expected_negative_ids=["re","im","extra"])
        self.assertTrue(r["candidate_literal_count_condition"])
        self.assertTrue(r["reference_leaf_recipe_verified"])
        self.assertFalse(r["upstream_leaf_form_equality_verified"])

    def test_independent_rank_and_quadratic_comparisons(self):
        rng=Random(21451205)
        for _ in range(60):
            n=rng.randrange(1,6); m=rng.randrange(0,7)
            cols=[[F(rng.randrange(-3,4),rng.randrange(1,4)) for _ in range(n)] for _ in range(m)]
            fac=compress_point_gram(cols,n)
            self.assertEqual(len(fac),rank(cols,n))
            for _ in range(3):
                x=[F(rng.randrange(-3,4),3) for _ in range(n)]
                a=sum(sum(i*j for i,j in zip(x,v))**2 for v in cols)
                b=sum(f["radicand"]*sum(i*j for i,j in zip(x,f["rational_vector"]))**2
                      for f in fac)
                self.assertEqual(a,b)

    def test_invalid_local_or_inventory_rejected(self):
        t=point(); t["nodes"][0]["pivot_value"]=[4,3]
        with self.assertRaisesRegex(ValueError,"B.40"):
            run(t)
        with self.assertRaisesRegex(ValueError,"inventory"):
            run(point(),ids=("a",))


if __name__=="__main__":
    unittest.main()
