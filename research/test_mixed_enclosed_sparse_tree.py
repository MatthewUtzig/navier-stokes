"""Integration tests for error-enclosed complex nodes and sparse terminal."""
from fractions import Fraction as F
import unittest
from check_mixed_interval_signed_tree import verify_mixed_tree
from b41_weighted_terminal_metric import sparse_weighted_terminal_certificate
from test_complex_node_error_absorption import diagonal_case
from test_mixed_interval_signed_tree import tree,zero_node,diag
from test_complex_node_weighted_realification import ri


class EnclosedSparseTests(unittest.TestCase):
    def test_error_enclosed_tree(self):
        c,I,H,E,G=diagonal_case()
        d=tree()
        d["nodes"][1].update(kind="complex_enclosed",front=H,
                             local={"node":c,"input_error":E,"front_error":G,
                                    "allocation":None})
        r=zero_node()
        r.update(input=H,base=H)
        d["nodes"][0].update(front=H,local=r)
        d["leaves"][0]["form"]=I
        x=verify_mixed_tree(d,F(1,2),[[],[]])
        self.assertEqual(x["status"],"reference-only-verified")
        self.assertEqual(x["node_receipts"]["child"]["row_cost_upper"],[F(1,4)])
        self.assertEqual(x["node_receipts"]["child"]["input_comparison_method"],"diagonal-psd")
        self.assertEqual(x["Q_lower_metric"],[[F(3,4),0],[0,F(3,4)]])
        self.assertEqual(x["lower_form"],x["total_form"])
        d["nodes"][1]["local"]["input_error"]=[[ri("1/16")]]
        with self.assertRaisesRegex(ValueError,"input error comparison"):
            verify_mixed_tree(d,F(1,2),[[],[]])

    def test_twelve_columns(self):
        d=tree()
        d["nodes"][1]["kind"]="real"
        for i,v in enumerate(d["nodes"]):
            local=zero_node()
            M=diag(2,"97/50") if i==0 else diag("97/50",2)
            cols=([[ri(0),ri("1/10")]] if i==0 else [[ri("1/10"),ri(0)]])*6
            local.update(input=M,pivots=[0,1],pivot_value=[ri(2),ri(2)],
                         negative_columns=cols)
            v["local"]=local
        d["leaves"][0]["form"]=diag("97/50",2)
        d["leaves"].append({"id":"leaf2","node":"root","form":diag(2,"97/50")})
        r=verify_mixed_tree(d,F(1,2),[[],[]])
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertEqual(r["negative_column_count"],12)
        self.assertEqual(r["index_method"],"sparse")
        self.assertEqual(r["bad_index_upper"],0)
        self.assertEqual(r["Q_lower_metric"],[[2,0],[0,2]])

    def test_sparse_gauge_and_free_quotient(self):
        cols=[{"weight":(1,1),"entries":[(0,2,2)]} for _ in range(7)]
        r=sparse_weighted_terminal_certificate([1,2,2],cols,F(1,2),
                                               [[0],[F(1,2)]],gauge=[0])
        self.assertTrue(r["pass_certificate"])
        self.assertEqual(r["retained_slaved_indices"],[1])
        self.assertEqual(r["Q_lower_metric"],[[F(4,5)]])
        with self.assertRaises(ValueError):
            sparse_weighted_terminal_certificate([1], [{"weight":(-1,0),"entries":[]}],
                                                 1,[[]],gauge=[0])
        with self.assertRaises(ValueError):
            sparse_weighted_terminal_certificate([1], [],1,[[]],omit_rows=[1])

if __name__=="__main__":
    unittest.main()
