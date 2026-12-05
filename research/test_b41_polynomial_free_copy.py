from copy import deepcopy
import unittest

from b41_polynomial_free_copy import SCHEMA, verify
from b41_polynomial_state_maps import verify as verify_chain
from test_b41_polynomial_state_maps import state, wrap
from test_b41_parametric_signed_tree import fixture, node


def example(L=()):
    old=[(0,0,0,0,"2"),(0,0,1,0,"1"),(0,1,0,0,"3"),(1,1,0,0,"-3")]
    dup=[(0,0,0,0,"2"),(0,0,1,0,"1"),(0,1,0,0,"1"),
         (0,2,0,0,"2"),(1,1,0,0,"-4"),(1,2,0,0,"3"),(2,2,0,0,"-5"),
         (0,2,0,1,"1"),(0,1,0,1,"-1")]
    return dict(schema=SCHEMA,old=state(1,1,old,L),copied=1,
                initial_slaved=1,duplicate_form_terms=[list(t) for t in dup])


class TestPolynomialFreeCopy(unittest.TestCase):
    def test_polynomial_copy_row_and_state_map(self):
        r=verify(example())
        self.assertEqual(r["status"],"CONSTRUCTED")
        self.assertEqual(r["inertia_increment"],[1,1,0])
        self.assertTrue(r["exact_hyperbolic_congruence_verified"])
        self.assertTrue(r["state_graph_equality_verified"])
        self.assertEqual(r["step"]["state_map_terms"],
                         [[0,0,0,0,"1"],[1,0,0,0,"2"],[1,0,0,1,"1"]])
        self.assertFalse(r["actual_PDE_IsState_verified"])

    def test_end_to_end_polynomial_chain(self):
        d=example()
        step=verify(d)["step"]
        t=step["form_terms"]
        r=verify_chain(wrap(d["old"],fixture(2,2,[node(None,front=t,leaf=t)]),[step],
                            q=[[0,0,0,0,"5"],[0,0,1,0,"1"]]))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertTrue(r["finite_dimensional_model_nonnegative_verified"])
        self.assertFalse(r["full_certificate_verified"])

    def test_correlated_polynomial_free_map(self):
        r=verify(example([(0,0,1,0,"1/4")]))
        self.assertIn([0,0,1,0,"1/4"],r["step"]["L_terms"])
        self.assertIn([1,0,1,1,"1/4"],r["step"]["L_terms"])
        self.assertTrue(r["state_graph_equality_verified"])

    def test_output_map_cap(self):
        d=example([(0,0,0,2,"1")])
        with self.assertRaisesRegex(ValueError,"constructed map outside chain input cap"):
            verify(d)

    def test_diagonal_mismatch(self):
        d=example(); d["duplicate_form_terms"][-1][-1]="-2"
        with self.assertRaisesRegex(ValueError,"diagonal restriction"):
            verify(d)

    def test_schema_and_dimension_limits(self):
        for field,value in (("copied",True),("copied",2),("initial_slaved",4)):
            d=example(); d[field]=value
            with self.assertRaises(ValueError):
                verify(d)
        d=example(); d["duplicate_form_terms"] += [[0,0,0,0,"1"]]
        with self.assertRaises(ValueError):
            verify(d)

if __name__=="__main__":
    unittest.main()
