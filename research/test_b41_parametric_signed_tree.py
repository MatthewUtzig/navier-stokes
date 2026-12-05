"""Exact polynomial tree assembly and conditional terminal regressions."""
from copy import deepcopy
from fractions import Fraction as F
import unittest

from b41_parametric_signed_tree import SCHEMA, prepare, verify


def node(parent,front=(),leaf=(),slack=(),cols=()):
    return dict(parent=parent,front_terms=[list(x) for x in front],
                leaf_terms=[list(x) for x in leaf],
                slack_terms=[list(x) for x in slack],
                negative_columns=[[list(x) for x in c] for c in cols])


def fixture(a,b,nodes,gauge=(),threshold="0",depth=3,cells=256):
    return dict(schema=SCHEMA,a=a,b=b,gauge=list(gauge),nodes=list(nodes),
                threshold=threshold,max_depth=depth,max_cells=cells)


def example():
    # root form diag(1,-1), child front cancels exactly.
    # root slack 2 on the free coordinate, loss from column (0,2) is 4;
    # child front diag(0,-2), slack 1 on slaved coordinate, extra free slack 1.
    root=node(None,slack=[(1,0,0,"2")],cols=[[(1,0,0,"2")]])
    child=node(0,front=[(1,1,0,0,"-2")],
               leaf=[(0,0,0,0,"1"),(1,1,0,0,"-1")],
               slack=[(0,0,0,"1"),(1,0,0,"1")])
    return fixture(1,1,[root,child],threshold="1/2")


class TestTree(unittest.TestCase):
    def test_exact_telescope_and_terminal(self):
        d=example()
        a,b,g,th,_,_,res,root=prepare(d)
        self.assertTrue(all(not p for mat in res for p in mat.values()))
        self.assertEqual(root[0,0],{(0,0):F(1)})
        self.assertEqual(root[1,1],{(0,0):F(-1)})
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertTrue(r["conditional_terminal_nonnegative"])
        self.assertFalse(r["state_hypotheses_verified"])
        self.assertEqual(r["root_index_receipt"]["positive_index_lower_bound"],1)
        self.assertFalse(r["full_certificate_verified"])

    def test_local_comparison_not_replaceable_by_root_index(self):
        d=example()
        d["nodes"][1]["leaf_terms"][0][-1]="0"
        r=verify(d)
        self.assertEqual(r["reason"],"local-node-not-certified")
        self.assertEqual(r["failed_node"],1)

    def test_correlated_rotating_root(self):
        t=[(0,0,0,0,"-1"),(0,0,1,0,"2"),(0,1,1,0,"4"),
           (0,1,2,0,"-4"),(1,1,0,0,"1"),(1,1,1,0,"-2")]
        d=fixture(1,1,[node(None,front=t,leaf=t)])
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertGreater(r["root_index_receipt"]["certified_leaves"],1)

    def test_gauge_cancellation(self):
        # front and outer product cancel gauge row and column identically.
        t=[(0,0,2,0,"1"),(0,1,1,0,"1"),(1,1,0,0,"2"),(2,2,0,0,"-1")]
        l=[(1,1,0,0,"1"),(2,2,0,0,"-1")]
        col=[[(0,1,0,"1"),(1,0,0,"1")]]
        d=fixture(2,1,[node(None,front=t,leaf=l,cols=col)],gauge=[0])
        self.assertEqual(verify(d)["status"],"CERTIFIED")
        d["nodes"][0]["front_terms"][0][-1]="0"
        # Local residual is now PSD, but root gauge independence fails.
        self.assertEqual(verify(d)["reason"],"root-gauge-not-identically-zero")

    def test_all_gauge_and_boundary(self):
        d=fixture(1,1,[node(None,front=[(1,1,0,0,"-1")],
                                  leaf=[(1,1,0,0,"-1")])],gauge=[0])
        self.assertEqual(verify(d)["status"],"CERTIFIED")
        d=example(); d["threshold"]="1"
        self.assertEqual(verify(d)["reason"],"root-index-not-certified")

    def test_budget_and_malformed_tree(self):
        d=example(); d["max_cells"]=1
        self.assertEqual(verify(d)["reason"],"global-cell-cap")
        for bad in ([node(None),node(None)],
                    [node(None),node(1)],
                    [node(1),node(0)],
                    [node(None),node(5)]):
            with self.assertRaises(ValueError):
                verify(fixture(1,1,bad))
        d=example(); d["gauge"]=[True]
        with self.assertRaises(ValueError):
            verify(d)
        d=example(); d["nodes"][0]["negative_columns"]=[[[0,2,0,"1"]]]
        with self.assertRaises(ValueError):
            verify(d)
        d=example(); d["nodes"][0]["front_terms"]=[[0,0,0,0,"1"],[0,0,0,0,"2"]]
        with self.assertRaises(ValueError):
            verify(d)


if __name__=="__main__":
    unittest.main()
