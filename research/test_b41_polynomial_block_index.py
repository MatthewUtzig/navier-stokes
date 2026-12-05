import copy
import unittest
from b41_polynomial_block_index import SCHEMA, verify


def fixture():
    # C-2I=Q^T diag(1,-1,1,-1,...) Q, Q=I+xE_{0,2}.
    return dict(schema=SCHEMA, dimension=8, frame_dimension=8,
                form_terms=[[i,i,0,0,"3" if i%2==0 else "1"] for i in range(8)]
                           + [[0,2,1,0,"1"],[2,2,2,0,"1"]],
                frame_terms=[[i,i,0,0,"1"] for i in range(8)] + [[0,2,1,0,"-1"]],
                threshold="2", blocks=[[2,1] for _ in range(4)], max_depth=2,max_cells=16)


class BlockIndex(unittest.TestCase):
    def test_threshold_precedes_congruence(self):
        r = verify(fixture())
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["positive_index_lower_bound"],4)
        self.assertEqual(len(r["verified_block_receipts"]),4)
        self.assertFalse(r["full_certificate_verified"])

    def test_coupling_rejected(self):
        d=fixture(); d["frame_terms"].pop()
        self.assertEqual(verify(d)["reason"],"OFF_BLOCK_COUPLING")

    def test_threshold_zero_is_not_same_problem(self):
        d=fixture(); d["threshold"]="0"
        self.assertEqual(verify(d)["reason"],"OFF_BLOCK_COUPLING")

    def test_excessive_positive_request(self):
        d=fixture(); d["blocks"][0][1]=2
        self.assertEqual(verify(d)["reason"],"BLOCK_INDEX_NOT_CERTIFIED")

    def test_global_budget(self):
        d=fixture(); d["max_cells"]=3
        self.assertEqual(verify(d)["reason"],"CELL_CAP")

    def test_rectangular_frame(self):
        d=fixture(); d["frame_dimension"]=4
        d["frame_terms"]=[[2*i,i,0,0,"1"] for i in range(4)]+[[0,1,1,0,"-1"]]
        d["blocks"]=[[1,1]]*4
        self.assertEqual(verify(d)["positive_index_lower_bound"],4)

    def test_dependent_frame_no_false_claim(self):
        d=fixture(); d["frame_dimension"]=2; d["blocks"]=[[2,2]]
        d["frame_terms"]=[[0,0,0,0,"1"],[0,1,0,0,"1"]]
        self.assertEqual(verify(d)["status"],"INCONCLUSIVE")

    def test_skipped_block(self):
        d=fixture(); d["blocks"][0][1]=0; d["max_cells"]=3
        self.assertEqual(verify(d)["positive_index_lower_bound"],3)

    def test_malformed(self):
        for change in ({"dimension":17},{"blocks":[[4,1]]},
                       {"frame_dimension":True},{"threshold":"2/1"},
                       {"form_terms":[[1,0,0,0,"0"]]}):
            d=fixture(); d.update(change)
            with self.assertRaises(ValueError):
                verify(d)

if __name__=="__main__":
    unittest.main()
