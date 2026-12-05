import importlib.util
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT/"packs"/"navier_stokes"/"interval_bernstein_coercivity"
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(PACK))
from registry import validate_pack
spec = importlib.util.spec_from_file_location("interval_bernstein_verify", PACK/"verify.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
verify,SCHEMA = module.verify,module.SCHEMA


def data(terms,n=2,threshold="0",depth=4,cells=128):
    return dict(schema=SCHEMA,dimension=n,terms=terms,threshold=threshold,
                max_depth=depth,max_cells=cells)


class IntervalBernsteinTests(unittest.TestCase):
    def test_registry_hashes_and_no_dispatch(self):
        r=validate_pack(PACK)
        self.assertTrue(r["manifest_valid"],r["errors"])
        self.assertTrue(r["artifact_hashes_valid"],r["errors"])
        self.assertFalse(r["execution_allowed"])
        self.assertFalse(r["dispatch_authorized"])

    def test_constant_boxes_exhaustive(self):
        intervals=list(combinations_with_replacement(range(-1,2),2))
        for a,b,c in product(intervals,repeat=3):
            t=[[0,0,0,0,*map(str,a)],[0,1,0,0,*map(str,b)],
               [1,1,0,0,*map(str,c)]]
            r=verify(data(t))
            expected=all(x>=0 and z>=0 and x*z>=y*y
                         for x,y,z in product(a,b,c))
            self.assertEqual(r["status"]=="CERTIFIED",expected)
            if not expected:
                self.assertEqual(r["status"],"BOX_COUNTEREXAMPLE")

    def test_uncertain_matrix_coercivity(self):
        t=[[0,0,0,0,"2","3"],[1,1,0,0,"2","3"],
           [0,1,1,1,"-1","1"]]
        r=verify(data(t,threshold="1"))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["certified_sign_patterns"],2)
        self.assertFalse(r["interval_provenance_verified"])

    def test_midpoint_false_acceptance(self):
        t=[[0,0,0,0,"1","1"],[1,1,0,0,"1","1"],[0,1,0,0,"0","2"]]
        r=verify(data(t))
        self.assertEqual(r["status"],"BOX_COUNTEREXAMPLE")
        self.assertEqual(r["sign_pattern"],[1,-1])
        v,w=map(F,r["vector"])
        self.assertEqual(v*v+4*v*w+w*w,F(r["shifted_quadratic"]))
        self.assertLess(F(r["shifted_quadratic"]),0)

    def test_subdivision_and_global_budget(self):
        t=[[0,0,2,0,"1","1"],[0,0,1,0,"-1","-1"],
           [0,0,0,0,"5/16","3/8"]]
        self.assertEqual(verify(data(t,n=1,threshold="1/16"))["status"],"CERTIFIED")
        r=verify(data([],n=4,cells=3))
        self.assertEqual(r["status"],"INCONCLUSIVE")
        self.assertEqual(r["visited"],3)
        self.assertEqual(r["certified_sign_patterns"],3)
        self.assertEqual(r["total_sign_patterns"],8)

    def test_malformed(self):
        for t in ([[0,0,0,0,"2","1"]],[[0,0,0,0,"0","1/1"]],
                  [[1,0,0,0,"0","1"]],[[0,0,5,0,"0","1"]],
                  [[0,0,0,0,"0","1"],[0,0,0,0,"0","2"]]):
            with self.assertRaises(ValueError):
                verify(data(t))


if __name__=="__main__":
    unittest.main()
