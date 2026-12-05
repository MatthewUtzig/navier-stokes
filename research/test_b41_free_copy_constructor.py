from copy import deepcopy
import unittest

from b41_free_copy_constructor import SCHEMA, verify
from b41_parametric_state_chain import verify as verify_chain
from test_b41_parametric_state_chain import wrap, state
from test_b41_parametric_signed_tree import fixture, node


def example(L="0"):
    old=[(0,0,0,0,"2"),(0,0,1,0,"1"),(0,1,0,0,"3"),(1,1,0,0,"-3")]
    dup=[(0,0,0,0,"2"),(0,0,1,0,"1"),(0,1,0,0,"1"),
         (0,2,0,0,"2"),(1,1,0,0,"-4"),(1,2,0,0,"3"),(2,2,0,0,"-5")]
    return dict(schema=SCHEMA,old=state(1,1,old,[[L]]),copied=1,
                initial_slaved=1,duplicate_form_terms=[list(t) for t in dup])


class TestFreeCopy(unittest.TestCase):
    def test_exact_construct_and_inertia(self):
        r=verify(example())
        self.assertEqual(r["status"],"CONSTRUCTED")
        self.assertTrue(r["diagonal_restriction_verified"])
        self.assertTrue(r["exact_hyperbolic_congruence_verified"])
        self.assertTrue(r["state_graph_equality_verified"])
        self.assertEqual(r["inertia_increment"],[1,1,0])
        self.assertEqual(r["step"]["state_map"],[["1"],["2"]])
        self.assertEqual(r["step"]["L"],[["0","0"],["1/2","-5/2"]])
        self.assertFalse(r["actual_PDE_IsState_verified"])

    def test_end_to_end_model(self):
        d=example()
        step=verify(d)["step"]
        terms=step["form_terms"]
        tree=fixture(2,2,[node(None,front=terms,leaf=terms)])
        r=verify_chain(wrap(d["old"],tree,[step],
                            q=[[0,0,0,0,"5"],[0,0,1,0,"1"]]))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertTrue(r["finite_dimensional_model_nonnegative_verified"])
        self.assertEqual(r["final_state_map"],[["1"],["2"]])
        self.assertFalse(r["full_certificate_verified"])

    def test_nonzero_old_free_map(self):
        r=verify(example("1/4"))
        self.assertEqual(r["step"]["L"],[["1/4","0"],["1","-5/2"]])
        self.assertTrue(r["state_graph_equality_verified"])

    def test_diagonal_mismatch(self):
        d=example(); d["duplicate_form_terms"][2][-1]="2"
        with self.assertRaisesRegex(ValueError,"diagonal restriction"):
            verify(d)

    def test_nonconstant_copy_row_rejected(self):
        d=example()
        # Add +y and -y to cancel on the duplicated diagonal.
        d["duplicate_form_terms"] += [[0,2,0,1,"1"],[0,1,0,1,"-1"]]
        with self.assertRaisesRegex(ValueError,"nonconstant copy row"):
            verify(d)

    def test_malformed_and_limits(self):
        for field,value in (("copied",0),("copied",True),("copied",2),
                            ("initial_slaved",4)):
            d=example(); d[field]=value
            with self.assertRaises(ValueError):
                verify(d)
        d=example(); d["duplicate_form_terms"] += [[0,0,0,0,"1"]]
        with self.assertRaises(ValueError):
            verify(d)

if __name__=="__main__":
    unittest.main()
