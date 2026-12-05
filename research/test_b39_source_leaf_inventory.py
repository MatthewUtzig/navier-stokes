from fractions import Fraction as F
from itertools import product
from copy import deepcopy
import unittest
from check_b39_source_leaf_inventory import assemble_source_leaves,verify_source_shaped_tree
from test_b39_b40_hybrid_tree import hybrid
from test_b39_b40_b41_interval_tree import diag


def source():
    return {"global":{"node":"r","form":[[1,2],[0,0]]},
            "cells":[{"id":"K","parts":["A","B","empty"],"part_of":["A","B"],
                      "piece_nodes":[["r"]*3 for _ in range(3)],
                      "embed":[[(1,0),(0,1)],[(0,0),(1,0)]],
                      "form":[[(2,0),(3,4)],[(5,-2),(7,0)]]}],
            "null_pairs":[{"id":"p","positive_node":"r","negative_node":"c",
                            "form":[[0,1],[3,4]]}],
            "credits":[{"id":"j","node":"r",
                        "owners":[{"cell":"K","row":0},{"cell":"K","row":1}],
                        "form":[[(1,0),(0,0)],[(0,0),(2,0)]]}]}


def run(s,**kw):
    args={"n":2,"expected_cells":{"K":["A","B","empty"]},
          "expected_null_pairs":["p"],"expected_credits":["j"]}
    args.update(kw)
    return assemble_source_leaves(s,**args)


def q_bounds(A,x):
    l=h=F(0)
    for i in range(len(x)):
        for j in range(len(x)):
            a,b=[v*x[i]*x[j] for v in A[i][j]]
            l+=min(a,b); h+=max(a,b)
    return l,h


class Tests(unittest.TestCase):
    def test_full_ordered_inventory_and_quad_identity(self):
        r=run(source())
        self.assertTrue(r["reference_leaf_recipe_verified"])
        self.assertFalse(r["upstream_leaf_form_equality_verified"])
        self.assertEqual(len(r["leaves"]),13)
        d={l["id"]:l["form"] for l in r["leaves"]}
        self.assertEqual(d["cell:K:A:B"],[[(0,0),(F(3,2),F(3,2))],
                                         [(F(3,2),F(3,2)),(4,4)]])
        self.assertEqual(d["cell:K:B:A"],[[(0,0),(F(5,2),F(5,2))],
                                         [(F(5,2),F(5,2)),(2,2)]])
        self.assertEqual(d["cell:K:empty:B"],[[(0,0)]*2]*2)
        for a,b in product(range(-3,4),repeat=2):
            actual=5*a*a+21*b*b+10*a*b
            bounds=[q_bounds(A,[a,b]) for A in d.values()]
            self.assertEqual(tuple(sum(v[i] for v in bounds) for i in (0,1)),
                             (actual,actual))

    def test_null_pair_and_credit_factor(self):
        d={l["id"]:l for l in run(source())["leaves"]}
        p=d["null:p:positive"]; n=d["null:p:negative"]
        self.assertEqual((p["node"],n["node"]),("r","c"))
        self.assertEqual(q_bounds(p["form"],[2,3]),(60,60))
        self.assertEqual(q_bounds(n["form"],[2,3]),(-60,-60))
        self.assertEqual(q_bounds(d["credit:j"]["form"],[2,3]),(62,62))

    def test_interval_embedding_vertex_enclosure(self):
        s={"global":{"node":"r","form":diag([0,0])},
           "cells":[{"id":"K","parts":["a"],"part_of":["a"],"piece_nodes":[["r"]],
                     "embed":[[([1,2],[-1,1]),(1,0)]],"form":[[(2,0)]]}],
           "null_pairs":[],"credits":[]}
        r=run(s,expected_cells={"K":["a"]},expected_null_pairs=[],expected_credits=[])
        A=r["leaves"][1]["form"]
        for p,q,a,b in product((1,2),(-1,1),range(-2,3),range(-2,3)):
            actual=2*((p*a+b)**2+(q*a)**2)
            l,h=q_bounds(A,[a,b])
            self.assertLessEqual(l,actual)
            self.assertGreaterEqual(h,actual)

    def test_source_shaped_hybrid_receipt(self):
        f=hybrid(); del f["leaves"]
        s={"global":{"node":"r","form":diag([0,0,1])},
           "cells":[{"id":"K","parts":["a"],"part_of":["a"],"piece_nodes":[["c"]],
                     "embed":[[(1,0),(0,1),(0,0)]],"form":[[(4,0)]]}],
           "null_pairs":[],"credits":[]}
        args={"expected_cells":{"K":["a"]},"expected_null_pairs":[],
              "expected_credits":[],"expected_negative_ids":["re","im"]}
        r=verify_source_shaped_tree(f,s,**args)
        self.assertTrue(r["positive_index_certified"])
        self.assertEqual(r["metric_margin_lower"],F(1,2))
        self.assertEqual(r["derived_leaf_ids"],["global","cell:K:a:a"])
        self.assertFalse(r["upstream_leaf_form_equality_verified"])
        f["leaves"]=[]
        with self.assertRaisesRegex(ValueError,"unexpected fields"):
            verify_source_shaped_tree(f,s,**args)

    def test_reject_source_inventory_substitution(self):
        s=source(); s["cells"]=[]
        with self.assertRaisesRegex(ValueError,"incomplete"):
            run(s)
        s=source(); s["cells"][0]["parts"]=["A","B"]
        with self.assertRaisesRegex(ValueError,"part inventory"):
            run(s)
        s=source(); s["cells"][0]["part_of"][0]="foreign"
        with self.assertRaisesRegex(ValueError,"part assignment"):
            run(s)
        s=source(); s["null_pairs"]=[]
        with self.assertRaisesRegex(ValueError,"null-pair inventory"):
            run(s)
        s=source(); s["credits"]=[]
        with self.assertRaisesRegex(ValueError,"credit inventory"):
            run(s)

    def test_reject_bad_node_symmetry_and_credit_owner(self):
        s=source(); s["cells"][0]["piece_nodes"][1][0]="other"
        with self.assertRaisesRegex(ValueError,"piece-node"):
            run(s)
        s=source(); s["credits"][0]["owners"][0]["row"]=2
        with self.assertRaisesRegex(ValueError,"credit owner"):
            run(s)
        s=source(); s["credits"][0]["owners"][0]["cell"]="absent"
        with self.assertRaisesRegex(ValueError,"credit owner"):
            run(s)

    def test_reject_id_ambiguity_and_leaf_work_cap(self):
        with self.assertRaisesRegex(ValueError,"identity"):
            run(source(),expected_cells={"K:x":["A","B"]})
        with self.assertRaisesRegex(ValueError,"leaf count"):
            run(source(),expected_cells={"K":[f"a{i}" for i in range(9)]})


if __name__=="__main__":
    unittest.main()
