import unittest
from b41_polynomial_block_index import DEBT_SCHEMA, verify
from test_b41_polynomial_block_index import fixture


def coupled():
    return dict(schema=DEBT_SCHEMA, dimension=2, frame_dimension=2,
                form_terms=[[0,0,0,0,"1"],[0,1,0,0,"2"],[1,1,0,0,"10"]],
                frame_terms=[[0,0,0,0,"1"],[1,1,0,0,"1"]],
                threshold="0", blocks=[[1,1],[1,1]],
                weights=["3","1"], max_depth=2, max_cells=16)


class WeightedDebt(unittest.TestCase):
    def test_weights_make_certificate_possible(self):
        d=coupled()
        r=verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["positive_index_lower_bound"],2)
        self.assertEqual(r["diagonal_debts"],["2/3","6"])
        d["weights"]=["1","1"]
        self.assertEqual(verify(d)["status"],"INCONCLUSIVE")

    def test_polynomial_sign_change(self):
        d=coupled()
        d["form_terms"].append([0,1,1,0,"-4"])
        self.assertEqual(verify(d)["diagonal_debts"],["2/3","6"])
        self.assertEqual(verify(d)["status"],"CERTIFIED")

    def test_impossible_positive_index(self):
        d=coupled(); d["form_terms"][-1][-1]="1"
        self.assertEqual(verify(d)["status"],"INCONCLUSIVE")

    def test_exact_frame_special_case(self):
        d=fixture(); d["schema"]=DEBT_SCHEMA; d["weights"]=["1"]*8
        r=verify(d)
        self.assertEqual(r["positive_index_lower_bound"],4)
        self.assertEqual(r["diagonal_debts"],["0"]*8)

    def test_skipped_block_still_costs_debt(self):
        d=coupled(); d["weights"]=["1","1"]; d["blocks"][1][1]=0
        self.assertEqual(verify(d)["status"],"INCONCLUSIVE")

    def test_bad_weights(self):
        for bad in ([],["0","1"],["-1","1"],[1,"1"],["2/2","1"]):
            d=coupled(); d["weights"]=bad
            with self.assertRaises(ValueError):
                verify(d)

if __name__=="__main__":
    unittest.main()
