"""Offline exact rational tests for forward monodromy/Gramian bounds."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import unittest

from dss_forward_monodromy_gramian import (
    SCHEMA, verify, robust_psd, _gram_box, _psd,
)


def diag(x):
    return [[x if i == j else 0 for j in range(3)] for i in range(3)]


def point(a):
    return [[[x,x] for x in row] for row in a]


def fixture():
    return {"schema": SCHEMA, "monodromy": point(diag(2)),
            "forward_gramian": point(diag(3)), "metric": diag(1),
            "q": "1/4", "r": 4, "m": 3, "c": 3}


def box(a, r):
    return tuple(tuple((F(a[i][j])-F(r[i][j]), F(a[i][j])+F(r[i][j]))
                       for j in range(3)) for i in range(3))


class ForwardGramianTest(unittest.TestCase):
    def check(self, data, status):
        out = verify(data)
        self.assertEqual(out["status"], status, out)
        self.assertIs(out["source_enclosures_verified"], False)
        self.assertIs(out["full_pde_certificate_verified"], False)
        self.assertIs(out["dispatch_authorized"], False)
        return out

    def test_exact_diagonal_width(self):
        out = self.check(fixture(), "CERTIFIED")
        for key in ("covariance_lower_scale", "covariance_upper_scale",
                    "width_lower_scale", "width_upper_scale"):
            self.assertEqual(out[key], "1")
        self.assertEqual(out["tail_factor"], "1")
        self.assertEqual(out["tail_ratio"], "1/4")

    def test_diagonal_interval(self):
        x = fixture()
        for i in range(3):
            x["monodromy"][i][i] = [2,"21/10"]
            x["forward_gramian"][i][i] = [3,"31/10"]
        x.update(r="441/100", c="31/10")
        out = self.check(x, "CERTIFIED")
        self.assertEqual(out["covariance_lower_scale"], "300/341")
        self.assertEqual(out["covariance_upper_scale"], "31/30")

    def test_nonnormal_forward_metric(self):
        p = [["356/27","16/9",0],["16/9","4/3",0],[0,0,"9/8"]]
        x = fixture()
        x.update(monodromy=point([[2,-8,0],[0,2,0],[0,0,3]]),
                 forward_gramian=point(p), metric=p, q="99/100",
                 r=1000, m=1, c=1)
        self.check(x, "CERTIFIED")

    def test_nonexpansion_is_inconclusive(self):
        x = fixture()
        x["monodromy"][0][0] = [1,1]
        out = self.check(x, "INCONCLUSIVE")
        self.assertIs(out["checks"]["expansion"], False)

    def test_uncertain_nonexpansion(self):
        x = fixture()
        x["monodromy"][0][0] = [1,2]
        self.check(x, "INCONCLUSIVE")

    def test_gramian_debt_and_forward_upper(self):
        for field, value, bad_check in [
            ("m", "31/10", "gramian_lower"),
            ("c", "29/10", "gramian_upper"),
            ("r", "399/100", "forward_upper"),
        ]:
            x = fixture()
            if field == "m":
                x["c"] = 4
            elif field == "c":
                x["m"] = 2
            elif field == "r":
                x["q"] = "1/3"
            x[field] = value
            out = self.check(x, "INCONCLUSIVE")
            self.assertIs(out["checks"][bad_check], False)

    def test_reject_bad_inputs(self):
        variants = [
            ("schema","other"), ("q",True), ("q",0), ("q",1),
            ("q",0.25), ("q","1/0"), ("r",1), ("r",3),
            ("m",0), ("m",4), ("metric",diag(0)), ("metric",diag(-1)),
            ("metric",[[1,2,0],[0,1,0],[0,0,1]]),
            ("monodromy",[]), ("monodromy",point(diag(2.0))),
            ("forward_gramian",point(diag(3.0))),
        ]
        for field,value in variants:
            with self.subTest(field=field,value=value):
                x = fixture()
                x[field] = value
                self.check(x, "REJECTED")
        x = fixture()
        x["monodromy"][0][0] = [3,2]
        self.check(x, "REJECTED")
        x = fixture()
        x["forward_gramian"][0][1] = [0,1]
        self.check(x, "REJECTED")
        x = fixture()
        x["dispatch_authorized"] = True
        self.check(x, "REJECTED")

    def test_psd_not_diagonally_dominant(self):
        a = [[1 if i == j else "9/10" for j in range(3)] for i in range(3)]
        self.assertTrue(robust_psd(box(a,diag(0))))

    def test_psd_corner_detects_bad_determinant(self):
        rad = [[0 if i == j else "3/4" for j in range(3)] for i in range(3)]
        self.assertFalse(robust_psd(box(diag(1),rad)))

    def test_sign_corner_matches_all_independent_vertices(self):
        for center, width in product((F(-1,2),F(0),F(1,2)),
                                     (F(0),F(1,8),F(1,2),F(3,4))):
            a = [[F(1) if i == j else center for j in range(3)] for i in range(3)]
            rad = [[F(1,10) if i == j else width for j in range(3)] for i in range(3)]
            B = box(a,rad)
            full = True
            for bits in product((0,1),repeat=3):
                v = [[B[i][i][0] if i == j else F(0) for j in range(3)] for i in range(3)]
                for (i,j),bit in zip(((0,1),(0,2),(1,2)),bits):
                    v[i][j] = v[j][i] = B[i][j][bit]
                full = full and _psd(v)
            self.assertEqual(robust_psd(B),full)

    def test_interval_gram_contains_endpoint_samples(self):
        M = tuple(tuple((F(i-j-1,3),F(i-j+2,3)) for j in range(3)) for i in range(3))
        P = tuple(tuple(F(x) for x in row) for row in [[3,1,-1],[1,4,2],[-1,2,3]])
        G = _gram_box(M,P)
        for bits in product((0,1),repeat=9):
            A = [[M[i][j][bits[3*i+j]] for j in range(3)] for i in range(3)]
            for i in range(3):
                for j in range(3):
                    v = sum(A[i][a]*P[a][b]*A[j][b] for a in range(3) for b in range(3))
                    self.assertLessEqual(G[i][j][0],v)
                    self.assertLessEqual(v,G[i][j][1])

if __name__ == "__main__":
    unittest.main()
