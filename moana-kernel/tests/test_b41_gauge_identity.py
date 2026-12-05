#!/usr/bin/env python3
import copy
import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "packs" / "navier_stokes" / "b41_gauge_identity"
spec = importlib.util.spec_from_file_location("gauge_identity", PACK/"verify.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
sys.path.insert(0,str(ROOT))
from registry import validate_pack


def fixture():
    return {"schema":mod.SCHEMA,"dimension":2,"slaved_dimension":1,
      "column_count":1,"parameter_count":2,"gauge_indices":[0],
      "column_terms":[[0,0,-1,"1"],[0,0,0,"1"],[0,0,1,"1"],
                      [1,0,-1,"2"],[1,0,0,"-1"]],
      "front_gain_terms":[
        [0,0,-1,-1,"1"],[0,0,-1,0,"2"],[0,0,-1,1,"2"],
        [0,0,0,0,"1"],[0,0,0,1,"2"],[0,0,1,1,"1"],
        [0,1,-1,-1,"2"],[0,1,-1,0,"1"],[0,1,-1,1,"2"],
        [0,1,0,0,"-1"],[0,1,0,1,"-1"]]}


class GaugeIdentityTests(unittest.TestCase):
    def test_correlated_identity(self):
        r=mod.verify(fixture())
        self.assertEqual(r["status"],"CERTIFIED_IDENTITY")
        self.assertEqual(r["checked_coefficients"],12)
        self.assertFalse(r["full_certificate_verified"])

    def test_mixed_term_missing(self):
        d=fixture()
        d["front_gain_terms"].pop()
        r=mod.verify(d)
        self.assertEqual(r["status"],"NONZERO_COEFFICIENT")
        self.assertEqual(r["witness"],[0,1,0,1,"1"])

    def test_midpoint_false_acceptance(self):
        d=fixture()
        d["front_gain_terms"][1][-1]="0"
        r=mod.verify(d)
        self.assertEqual(r["witness"],[0,0,-1,0,"-2"])

    def test_empty_columns_constant(self):
        d=dict(fixture(),parameter_count=0,column_count=0,
               front_gain_terms=[],column_terms=[])
        self.assertEqual(mod.verify(d)["status"],"CERTIFIED_IDENTITY")
        d["front_gain_terms"]=[[0,1,-1,-1,"1/2"]]
        self.assertEqual(mod.verify(d)["status"],"NONZERO_COEFFICIENT")

    def test_bad_input(self):
        for key,value in [("gauge_indices",[True]),("gauge_indices",[1]),
            ("gauge_indices",[0,0]),("dimension",13),
            ("front_gain_terms",[[1,0,-1,-1,"1"]]),
            ("column_terms",[[0,0,0,"1e999999999"]]),
            ("column_terms",[[0,0,0,"2/2"]]),
            ("column_terms",[[0,0,0,"1"],[0,0,0,"1"]])]:
            d=fixture()
            d[key]=value
            with self.subTest(key=key,value=value), self.assertRaises(ValueError):
                mod.verify(d)

    def test_registry_denies_execution(self):
        r=validate_pack(PACK)
        self.assertTrue(r["manifest_valid"],r["errors"])
        self.assertTrue(r["artifact_hashes_valid"],r["errors"])
        self.assertFalse(r["execution_allowed"])
        self.assertFalse(r["dispatch_authorized"])


if __name__=="__main__":
    unittest.main(verbosity=2)
