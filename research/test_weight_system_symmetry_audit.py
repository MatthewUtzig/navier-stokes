import copy
import unittest
from weight_system_symmetry_audit import SCHEMA, EPS_STEPS, MU_STEPS, verify_system


def scalar(kind, val="1"):
    order, decay = {"strain": (2, 0), "vorticity": (2, 0),
                    "eps": (0, 1), "mu": (0, 2)}[kind]
    def half():
        return {"t_breaks": ["0", "1"], "x_breaks": ["0", "1"],
                "pieces": [[[[0, 0, val]]]]}
    return {"schema": "navier_stokes.spline_weight_predicates.v1",
            "kind": kind, "decay": decay,
            "central_radius": "1" if order else None,
            "max_subdivision_depth": 0,
            "chart": {"schema": "navier_stokes.spline_polynomial_joins.v1",
                      "join_order": order, "upper": half(), "lower": half()}}


def cls(val="1"):
    return {"strain": scalar("strain", val), "vorticity": scalar("vorticity", val)}


def step(a="1", b="1"):
    return {"t_breaks": ["0", "1"], "x_breaks": ["0", "1"],
            "upper": [[a]], "lower": [[b]], "decay": -1}


def piece(kind, a="1", b="1", label=None, default=False):
    p = {"modes": {"default": default, "exceptions": [] if label is None else [label]},
         "weight": scalar(kind)}
    p.update({k: step(a, b) for k in (EPS_STEPS if kind == "eps" else MU_STEPS)})
    if kind == "mu":
        p["eta"] = "1/2"
    return p


def system():
    return {"schema": SCHEMA, "chart_params": {"L0": "1", "rc": "1/2",
                                              "eps": "1/16", "m": 19},
            "central_radius": "1", "c": "1/2", "c_mu": "1/3",
            "classes": [cls()], "class_of": {"default": 0, "exceptions": []},
            "eps": [piece("eps", "1", "2", [7, 3], True),
                    piece("eps", "2", "1", [7, -3], True)],
            "mu": [piece("mu")], "eps_mirror": [1, 0], "mu_mirror": [0]}


class WeightSystemTests(unittest.TestCase):
    def test_full_normalized_system(self):
        r = verify_system(system())
        self.assertTrue(r["normalized_weight_values_verified"])
        self.assertTrue(r["normalized_flip_closed_values_verified"])
        self.assertEqual(r["step_values"], 36)
        self.assertFalse(r["weight_instance_verified"])
        self.assertFalse(r["full_certificate_verified"])

    def test_empty_piece_collections_allowed(self):
        c = system()
        c["eps"] = c["mu"] = c["eps_mirror"] = c["mu_mirror"] = []
        self.assertTrue(verify_system(c)["normalized_weight_values_verified"])

    def test_box_sos_in_full_system(self):
        c = system()
        for q in c["eps"]:
            w = q["weight"]
            for side in ("upper", "lower"):
                w["chart"][side]["pieces"][0][0] = [
                    [0, 0, "1"], [1, 0, "-6"], [2, 0, "9"]]
            witness = {"method": "sos", "terms": [
                ["1", 0, [[0, 0, "-1"], [1, 0, "3"]]]]}
            q["weight"] = {
                "schema": "navier_stokes.spline_weight_box_sos.v1",
                "weight": w,
                "upper_witnesses": [[copy.deepcopy(witness)]],
                "lower_witnesses": [[copy.deepcopy(witness)]]}
        r = verify_system(c)
        self.assertEqual(r["sos_squares"], 4)
        self.assertTrue(r["normalized_flip_closed_values_verified"])

    def test_chart_boundary_exact(self):
        c = system()
        c["chart_params"]["eps"] = "1/8"
        with self.assertRaisesRegex(ValueError, "chart parameters"):
            verify_system(c)
        c = system()
        c["chart_params"]["m"] = True
        with self.assertRaisesRegex(ValueError, "integer"):
            verify_system(c)

    def test_global_coercivity_boundary(self):
        c = system()
        c["c_mu"] = "1"
        with self.assertRaisesRegex(ValueError, "coercivity"):
            verify_system(c)

    def test_global_core_radius(self):
        c = system()
        c["central_radius"] = "1/2"
        with self.assertRaisesRegex(ValueError, "central radius"):
            verify_system(c)

    def test_missing_step_field(self):
        c = system()
        del c["eps"][0]["t3"]
        with self.assertRaisesRegex(ValueError, "fields"):
            verify_system(c)

    def test_negative_or_zero_step(self):
        for v in ("0", "-1/1000000000000000000"):
            c = system()
            c["eps"][0]["scale"]["lower"][0][0] = v
            with self.assertRaisesRegex(ValueError, "strictly positive"):
                verify_system(c)

    def test_incomplete_step_table(self):
        c = system()
        c["mu"][0]["share"]["upper"] = []
        with self.assertRaisesRegex(ValueError, "incomplete step"):
            verify_system(c)

    def test_eta_positive(self):
        c = system()
        c["mu"][0]["eta"] = "0"
        with self.assertRaisesRegex(ValueError, "eta"):
            verify_system(c)

    def test_flip_permutation_bijection(self):
        c = system()
        c["eps_mirror"] = [0, 0]
        with self.assertRaisesRegex(ValueError, "permutation"):
            verify_system(c)

    def test_cofinite_mode_default_matters(self):
        c = system()
        c["eps"][1]["modes"]["default"] = False
        with self.assertRaisesRegex(ValueError, "mirror mismatch"):
            verify_system(c)

    def test_wrong_flip_label(self):
        c = system()
        c["eps"][1]["modes"]["exceptions"] = [[-7, 3]]
        with self.assertRaisesRegex(ValueError, "mirror mismatch"):
            verify_system(c)

    def test_step_decay_mirror(self):
        c = system()
        c["eps"][1]["share1"]["decay"] = 0
        with self.assertRaisesRegex(ValueError, "mirror mismatch"):
            verify_system(c)

    def test_class_negation_detects_unlisted_partner(self):
        c = system()
        c["classes"].append(cls("2"))
        c["class_of"]["exceptions"] = [[[1, 2], 1]]
        with self.assertRaisesRegex(ValueError, "negation mismatch"):
            verify_system(c)

    def test_class_flip_detects_unlisted_partner(self):
        c = system()
        c["classes"].append(cls("2"))
        c["class_of"]["exceptions"] = [[[1, 2], 1], [[-1, -2], 1]]
        with self.assertRaisesRegex(ValueError, "flip mismatch"):
            verify_system(c)
        c["class_of"]["exceptions"] += [[[1, -2], 1], [[-1, 2], 1]]
        self.assertTrue(verify_system(c)["normalized_flip_closed_values_verified"])

    def test_class_aliases_compare_values_not_indices(self):
        c = system()
        c["classes"].append(cls())
        c["class_of"]["exceptions"] = [[[1, 2], 1]]
        self.assertTrue(verify_system(c)["normalized_flip_closed_values_verified"])

    def test_default_class_must_be_self_mirror(self):
        c = system()
        c["central_radius"] = "1/2"
        for kind in ("strain", "vorticity"):
            w = c["classes"][0][kind]
            w["central_radius"] = "1/2"
            for side in ("upper", "lower"):
                h = w["chart"][side]
                h["t_breaks"] = ["0", "1/2", "1"]
                h["pieces"] = [[[[0, 0, "1"]]], [[[0, 0, "1"]]]]
        # 1+(t-1/2)^3 x^3 on the upper outer cell, C2 at t=1/2 and x=0.
        c["classes"][0]["strain"]["chart"]["upper"]["pieces"][1][0] += [
            [3, 3, "1"], [2, 3, "-3/2"], [1, 3, "3/4"], [0, 3, "-1/8"]]
        c["classes"][0]["strain"]["max_subdivision_depth"] = 4
        with self.assertRaisesRegex(ValueError, "default class not flip closed"):
            verify_system(c)


if __name__ == "__main__":
    unittest.main()
