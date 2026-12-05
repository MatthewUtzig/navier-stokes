"""Adversarial replay tests: independently discharge complete leaf covers."""
from copy import deepcopy
from fractions import Fraction as F
import unittest

from b41_bernstein_positive_index import verify, input_digest
from b41_bernstein_index_replay import replay, validate_paths
from test_b41_bernstein_positive_index import fixture


def rotating():
    return fixture(2,[(0,0,0,0,-1),(0,0,1,0,2),(0,1,1,0,4),
                      (0,1,2,0,-4),(1,1,0,0,1),(1,1,1,0,-2)],1)


class TestReplay(unittest.TestCase):
    def test_emission_replay(self):
        d=rotating()
        r=verify(d)
        receipt=r["cover_receipt"]
        self.assertIsNotNone(receipt)
        q=replay(d,receipt)
        self.assertEqual(q["status"],"CERTIFIED")
        self.assertEqual(q["positive_index_lower_bound"],r["positive_index_lower_bound"])
        self.assertEqual(q["visited"],r["visited"])
        self.assertFalse(q["dispatch_authorized"])

    def test_no_partial_receipt(self):
        d=rotating()
        d["max_cells"]=1
        self.assertIsNone(verify(d)["cover_receipt"])

    def test_tampered_cover(self):
        d=rotating()
        r=verify(d)["cover_receipt"]
        for paths in ([],["0","1","2"],["0","0","1","2","3"],
                      ["","0"],["0","1","2","4"],["01230123"],
                      [True],["00","01","02","03","1","2"]):
            bad=deepcopy(r)
            bad["leaf_paths"]=paths
            with self.assertRaises(ValueError):
                replay(d,bad)
        # Complete geometry does not imply the numerical leaf bound.
        bad=deepcopy(r)
        bad["leaf_paths"]=[""]
        self.assertEqual(replay(d,bad)["status"],"INCONCLUSIVE")

    def test_input_binding(self):
        d=rotating()
        r=verify(d)["cover_receipt"]
        d["threshold"]="1/10"
        with self.assertRaises(ValueError):
            replay(d,r)
        # A forged matching digest still requires a true inequality.
        d["threshold"]="10"
        r["input_sha256"]=input_digest(d)
        self.assertEqual(replay(d,r)["status"],"INCONCLUSIVE")

    def test_mixed_depth_and_budget(self):
        paths=["00","01","02","03","1","2","3"]
        self.assertEqual(validate_paths(paths,2,9),frozenset(paths))
        with self.assertRaises(ValueError):
            validate_paths(paths,2,8)
        with self.assertRaises(ValueError):
            validate_paths(paths,1,9)

    def test_noncanonical_order_and_strict_boundary(self):
        d=rotating()
        r=verify(d)["cover_receipt"]
        r["leaf_paths"].reverse()
        self.assertEqual(replay(d,r)["status"],"CERTIFIED")
        d=fixture(2,[(0,0,0,0,1)],0)
        r["input_sha256"]=input_digest(d)
        r["leaf_paths"]=[""]
        self.assertEqual(replay(d,r)["status"],"INCONCLUSIVE")

    def test_schema(self):
        d=rotating()
        r=verify(d)["cover_receipt"]
        r["dispatch_authorized"]=True
        with self.assertRaises(ValueError):
            replay(d,r)


if __name__=="__main__":
    unittest.main()
