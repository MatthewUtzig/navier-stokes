import unittest
from fractions import Fraction as F
from b41_local_frame_cover import SCHEMA, restrict, verify


def fixture():
    return dict(schema=SCHEMA, dimension=2,
                form_terms=[[0,0,0,0,"3/4"],[0,0,1,0,"-1"],
                            [1,1,0,0,"-1/4"],[1,1,1,0,"1"]],
                threshold="0", min_positive=1,max_depth=2,max_cells=16,
                leaves=[dict(path=str(c),frame_dimension=1,
                             frame_terms=[[c//2,0,0,0,"1"]],blocks=[[1,1]],weights=None)
                        for c in range(4)])


class LocalFrames(unittest.TestCase):
    def test_rotating_positive_direction(self):
        r=verify(fixture())
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["positive_index_lower_bound"],1)
        self.assertEqual(r["visited_cells"],9)
        self.assertEqual(len(r["leaf_receipts"]),4)
        self.assertFalse(r["full_certificate_verified"])

    def test_wrong_local_frame(self):
        d=fixture(); d["leaves"][0]["frame_terms"]=[[1,0,0,0,"1"]]
        self.assertEqual(verify(d)["reason"],"LEAF_INDEX_NOT_CERTIFIED")

    def test_incomplete_overlap_and_duplicates(self):
        for paths in (["0","1","2"],["0","1","2","2"],["","0","1","2"],["0","1","2","30"]):
            d=fixture(); d["leaves"]=d["leaves"][:len(paths)]
            for leaf,path in zip(d["leaves"],paths):
                leaf["path"]=path
            with self.assertRaises(ValueError):
                verify(d)

    def test_budget_and_index_request(self):
        d=fixture(); d["max_cells"]=8
        self.assertEqual(verify(d)["reason"],"CELL_CAP")
        d=fixture(); d["min_positive"]=2
        self.assertEqual(verify(d)["reason"],"LEAF_INDEX_NOT_CERTIFIED")

    def test_restrict_two_axes(self):
        # path 2 then 1 = [1/2,3/4] x [1/4,1/2].
        self.assertEqual(restrict({(1,1):F(1)},"21"),
                         {(0,0):F(1,8),(1,0):F(1,16),
                          (0,1):F(1,8),(1,1):F(1,16)})

    def test_local_weighted_debt(self):
        d=fixture()
        d["form_terms"]=[[0,0,0,0,"1"],[0,1,0,0,"2"],[1,1,0,0,"10"]]
        d["min_positive"]=2
        d["leaves"]=[dict(path="",frame_dimension=2,
                          frame_terms=[[0,0,0,0,"1"],[1,1,0,0,"1"]],
                          blocks=[[1,1],[1,1]],weights=["3","1"])]
        self.assertEqual(verify(d)["positive_index_lower_bound"],2)

if __name__=="__main__":
    unittest.main()
