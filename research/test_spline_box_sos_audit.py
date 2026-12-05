import copy
import unittest
from fractions import Fraction as F

from spline_box_sos_audit import check_sos, verify_sos_weight, SCHEMA
from spline_weight_predicates_audit import verify_weight, positivity

BOX = (F(0), F(1), F(0), F(1))
SQUARE = [[0, 0, "1"], [1, 0, "-6"], [2, 0, "9"]]
ROOT = [[0, 0, "-1"], [1, 0, "3"]]


def weight(poly=SQUARE):
    def half():
        return {"t_breaks": ["0", "1"], "x_breaks": ["0", "1"],
                "pieces": [[copy.deepcopy(poly)]]}
    return {"schema": "navier_stokes.spline_weight_predicates.v1",
            "kind": "eps", "decay": 1, "central_radius": None,
            "max_subdivision_depth": 4,
            "chart": {"schema": "navier_stokes.spline_polynomial_joins.v1",
                      "join_order": 0, "upper": half(), "lower": half()}}


def cert():
    w = {"method": "sos", "terms": [["1", 0, ROOT]]}
    return {"schema": SCHEMA, "weight": weight(),
            "upper_witnesses": [[copy.deepcopy(w)]],
            "lower_witnesses": [[copy.deepcopy(w)]]}


class BoxSOSTest(unittest.TestCase):
    def test_non_dyadic_double_zero(self):
        with self.assertRaisesRegex(ValueError, "unresolved"):
            verify_weight(weight())
        r = verify_sos_weight(cert())
        self.assertEqual(r["positivity_methods"], {"sos": 2, "bernstein": 0})
        self.assertEqual(r["certified_lower_bound"], "0")
        self.assertFalse(r["full_certificate_verified"])
        self.assertFalse(r["upstream_mapping_verified"])

    def test_weighted_square_on_translated_box(self):
        box = (F(1, 3), F(2, 3), F(1, 4), F(3, 4))
        # (t-1/3)(3/4-x)
        poly = {(1, 0): F(3, 4), (1, 1): F(-1),
                (0, 0): F(-1, 4), (0, 1): F(1, 3)}
        self.assertEqual(check_sos(poly, box, [["1", 9, [[0, 0, "1"]]]], [0]), 0)

    def test_zero(self):
        self.assertEqual(check_sos({}, BOX, [], [0]), 0)

    def test_exact_tiny_identity_failure(self):
        c = cert()
        for side in ("upper", "lower"):
            c["weight"]["chart"][side]["pieces"][0][0][0][2] = "999999999999999999/1000000000000000000"
        with self.assertRaisesRegex(ValueError, "identity"):
            verify_sos_weight(c)

    def test_negative_multiplier(self):
        c = cert()
        c["upper_witnesses"][0][0]["terms"][0][0] = "-1"
        with self.assertRaisesRegex(ValueError, "positive"):
            verify_sos_weight(c)

    def test_bad_mask(self):
        for mask in (16, -1, True):
            c = cert()
            c["upper_witnesses"][0][0]["terms"][0][1] = mask
            with self.assertRaisesRegex(ValueError, "mask"):
                verify_sos_weight(c)

    def test_wrong_square(self):
        c = cert()
        c["lower_witnesses"][0][0]["terms"][0][2][0][2] = "-2"
        with self.assertRaisesRegex(ValueError, "identity"):
            verify_sos_weight(c)

    def test_incomplete_and_extra_coverage(self):
        for witnesses in ([], [[]], [[{}, {}]]):
            c = cert()
            c["upper_witnesses"] = witnesses
            with self.assertRaisesRegex(ValueError, "incomplete"):
                verify_sos_weight(c)

    def test_shape_and_decay_not_bypassed(self):
        c = cert()
        c["weight"]["decay"] = 2
        with self.assertRaisesRegex(ValueError, "decay"):
            verify_sos_weight(c)
        c = cert()
        c["weight"]["chart"]["upper"]["pieces"][0][0].append([0, 1, "1"])
        c["weight"]["chart"]["lower"]["pieces"][0][0].append([0, 1, "1"])
        with self.assertRaisesRegex(ValueError, "origin"):
            verify_sos_weight(c)

    def test_mixed_methods(self):
        c = cert()
        c["weight"] = weight([[0, 0, "1"]])
        c["upper_witnesses"] = [[{"method": "sos", "terms": [["1", 0, [[0, 0, "1"]]]]}]]
        c["lower_witnesses"] = [[{"method": "bernstein"}]]
        r = verify_sos_weight(c)
        self.assertEqual(r["positivity_methods"], {"sos": 1, "bernstein": 1})
        self.assertEqual(r["bernstein_boxes_checked"], 1)

    def test_global_term_budget(self):
        with self.assertRaisesRegex(ValueError, "budget"):
            check_sos({(0, 0): F(1)}, BOX, [["1", 0, [[0, 0, "1"]]]], [512])

    def test_negative_polynomial_cannot_pass(self):
        with self.assertRaisesRegex(ValueError, "identity"):
            check_sos({(0, 0): F(-1)}, BOX, [["1", 0, [[0, 0, "1"]]]], [0])


if __name__ == "__main__":
    unittest.main()
