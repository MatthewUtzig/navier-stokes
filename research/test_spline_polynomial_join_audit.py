import copy
import json
import unittest
from fractions import Fraction as F
from spline_polynomial_join_audit import SCHEMA, trace, unique, verify


def half(p, t=None, x=None):
    t = t or ["0", "1"]
    x = x or ["0", "1"]
    return {"t_breaks": t, "x_breaks": x,
            "pieces": [[copy.deepcopy(p) for _ in x[1:]] for _ in t[1:]]}


def sample(a=2):
    return {"schema": SCHEMA, "join_order": a,
            "upper": half([[1,1,"2"], [0,2,"3"]]),
            "lower": half([[1,1,"-2"], [0,2,"3"]])}


class PolynomialJoins(unittest.TestCase):
    def test_reflection(self):
        r = verify(sample())
        self.assertEqual(r["trace_equalities"]["plane"], 3)
        self.assertFalse(r["full_certificate_verified"])
        self.assertFalse(r["upstream_mapping_verified"])

    def test_bad_parity(self):
        d = sample()
        d["lower"]["pieces"][0][0][0][2] = "2"
        with self.assertRaisesRegex(ValueError, "order 1"):
            verify(d)

    def test_hidden_tangential_mismatch(self):
        # t(1-t)x has zero x-jets at t=0,1 but not as trace polynomials.
        d = sample()
        d["upper"]["pieces"][0][0] += [[2,1,"1"]]
        d["upper"]["pieces"][0][0][0][2] = "1"
        with self.assertRaisesRegex(ValueError, "plane.*order 1"):
            verify(d)

    def test_second_derivative_factor(self):
        self.assertEqual(trace({(3,2): F(2)}, 0, F(1,2), 2), {2: F(6)})
        d = sample()
        d["lower"]["pieces"][0][0][1][2] = "4"
        with self.assertRaisesRegex(ValueError, "order 2"):
            verify(d)

    def test_value_only(self):
        d = sample(0)
        d["lower"]["pieces"][0][0][0][2] = "12"
        self.assertEqual(verify(d)["trace_equalities"]["plane"], 1)

    def test_different_height_meshes(self):
        d = sample()
        d["upper"] = half([[0,0,"1"]], ["0","1/3","1"], ["0","1/2","1"])
        d["lower"] = half([[0,0,"1"]], ["0","1/3","1"], ["0","1/4","3/4","1"])
        self.assertEqual(verify(d)["trace_equalities"], {"time":15,"height":18,"plane":6})

    def test_internal_time_C2_and_C3_jump(self):
        d = {"schema": SCHEMA,"join_order":2,
             "upper":half([],["0","1/2","1"]),"lower":half([],["0","1/2","1"])}
        # (t-1/2)^3 x^3 on upper right: C2 at t=1/2 and x=0.
        d["upper"]["pieces"][1][0] = [[0,3,"-1/8"],[1,3,"3/4"],[2,3,"-3/2"],[3,3,"1"]]
        verify(d)
        d["upper"]["pieces"][1][0][0][2] = "1/8"
        with self.assertRaisesRegex(ValueError, "t interface"):
            verify(d)

    def test_internal_height_C2(self):
        d = {"schema":SCHEMA,"join_order":2,
             "upper":half([],x=["0","1/2","1"]),"lower":half([])}
        d["upper"]["pieces"][0][1] = [[0,0,"-1/8"],[0,1,"3/4"],[0,2,"-3/2"],[0,3,"1"]]
        verify(d)
        d["upper"]["pieces"][0][1][3][2] = "2"
        with self.assertRaisesRegex(ValueError, "x interface"):
            verify(d)

    def test_mesh_and_coverage_rejections(self):
        for key, bad in [("t_breaks",["0","1/2","1/2","1"]),
                         ("x_breaks",["0","1/2"]),("pieces",[])]:
            d = sample()
            d["upper"][key] = bad
            with self.subTest(key=key), self.assertRaises(ValueError):
                verify(d)
        d = sample()
        d["upper"] = half([],t=["0","1/2","1"])
        with self.assertRaisesRegex(ValueError, "meshes differ"):
            verify(d)

    def test_nonexact_and_duplicate_rejections(self):
        for term in [[0,0,0.5], [0,0,"2/4"], [True,0,"1"], [33,0,"1"],
                     [1,1,"0"]]:
            d = sample()
            d["upper"]["pieces"][0][0].append(term)
            with self.subTest(term=term), self.assertRaises(ValueError):
                verify(d)
        with self.assertRaises(ValueError):
            json.loads('{"schema":"a","schema":"b"}', object_pairs_hook=unique)

    def test_cancelled_trace_coefficients(self):
        self.assertEqual(trace({(0,1):F(-1,2),(1,1):F(1)},0,F(1,2),0),{})
        d = sample()
        d["join_order"] = True
        with self.assertRaises(ValueError):
            verify(d)


if __name__ == "__main__":
    unittest.main()
