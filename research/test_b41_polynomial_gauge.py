import unittest
from b41_polynomial_gauge import SCHEMA, verify
from b41_polynomial_state_maps import verify as verify_chain
from test_b41_polynomial_state_maps import state, wrap
from test_b41_parametric_signed_tree import fixture, node


def example(L=()):
    t=[(0,0,0,0,"1"),(0,1,0,1,"-1"),(1,1,0,2,"1"),(2,2,0,0,"-1")]
    # Null columns (y,1) and (xy,x); normalize with (1-x^2,x).
    return dict(schema=SCHEMA,old=state(2,1,t,L),initial_slaved=2,gauge=[1],
                null_vector_count=2,null_terms=[[0,0,0,1,"1"],[1,0,0,0,"1"],
                 [0,1,1,1,"1"],[1,1,1,0,"1"]],
                right_inverse_terms=[[0,0,0,0,"1"],[0,0,2,0,"-1"],[1,0,1,0,"1"]])


class TestPolynomialGauge(unittest.TestCase):
    def test_normalization_and_congruence(self):
        r=verify(example())
        self.assertEqual(r["status"],"CONSTRUCTED")
        self.assertEqual(r["inertia_change"],[0,0,-1])
        self.assertTrue(r["right_inverse_verified"])
        self.assertTrue(r["state_graph_equality_verified"])
        self.assertEqual(r["normalized_null_terms"],[[0,0,0,1,"1"],[1,0,0,0,"1"]])
        self.assertEqual(r["step"]["state_map_terms"],[[0,0,0,0,"1"],[0,1,0,1,"-1"]])
        self.assertFalse(r["actual_PDE_IsState_verified"])

    def test_end_to_end_gauge_model(self):
        d=example(); s=verify(d)["step"]; t=s["form_terms"]
        q=[[0,0,0,0,"1"],[0,1,0,1,"-1"],[1,1,0,2,"1"]]
        r=verify_chain(wrap(d["old"],fixture(1,1,[node(None,front=t,leaf=t)],
                                            threshold="1/2"),[s],q))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["conditional_lower_metric_terms"],
                         [[0,0,0,0,"1/2"],[0,1,0,1,"-1/2"],
                          [1,0,0,1,"-1/2"],[1,1,0,2,"1/2"]])
        self.assertTrue(r["finite_dimensional_model_nonnegative_verified"])
        self.assertFalse(r["full_certificate_verified"])

    def test_nonzero_free_map(self):
        d=example([(0,0,0,0,"2"),(1,0,1,0,"1")])
        s=verify(d)["step"]
        self.assertEqual(s["L_terms"],[[0,0,0,0,"2"],[0,0,1,1,"-1"]])

    def test_null_and_inverse_mutation(self):
        d=example(); d["null_terms"][0][-1]="2"
        with self.assertRaisesRegex(ValueError,"not null"):
            verify(d)
        d=example(); d["right_inverse_terms"][1][-1]="-2"
        with self.assertRaisesRegex(ValueError,"right inverse"):
            verify(d)

    def test_all_gauge_and_output_degree_rejected(self):
        d=example(); d["gauge"]=[0,1]
        with self.assertRaisesRegex(ValueError,"gauge coordinates"):
            verify(d)
        d=example([(1,0,0,2,"1")])
        with self.assertRaisesRegex(ValueError,"constructed map outside"):
            verify(d)

    def test_nonterminal_free_coupling_is_not_null(self):
        d=example(); d["old"]["form_terms"] += [[1,2,0,0,"1"]]
        with self.assertRaisesRegex(ValueError,"not null"):
            verify(d)

if __name__=="__main__":
    unittest.main()
