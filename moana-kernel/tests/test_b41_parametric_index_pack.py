"""Focused tests of the offline, pinned B.41 parametric index pack."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"moana-kernel"))
from build_b41_parametric_index_pack import PINS,assemble
from registry import validate_pack


class PackTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(dir=ROOT)
        self.addCleanup(tmp.cleanup)
        self.tmp=Path(tmp.name); self.pack=self.tmp/"pack"
        self.report=assemble(ROOT,self.pack)

    def raw(self,x):
        return x if type(x) is bytes else json.dumps(x,allow_nan=False).encode()

    def call(self,x):
        return subprocess.run([sys.executable,"-B",str(self.pack/"verify.py")],
                              input=self.raw(x),capture_output=True,timeout=8)

    def result(self,x):
        raw=self.raw(x); proc=self.call(raw)
        self.assertEqual(proc.returncode,0,proc.stderr)
        out=json.loads(proc.stdout)
        self.assertEqual(out["input_sha256"],hashlib.sha256(raw).hexdigest())
        for k in ("input_bounds_independently_validated","upstream_certificate_verified","dispatch_authorized"):
            self.assertIs(out[k],False)
        return out

    def example(self,name="example.json"):
        return json.loads((self.pack/name).read_text())

    def test_deterministic_fail_closed(self):
        other=self.tmp/"other"
        self.assertEqual(self.report,assemble(ROOT,other))
        self.assertEqual(sorted(p.name for p in self.pack.iterdir()),sorted(p.name for p in other.iterdir()))
        for p in self.pack.iterdir():
            self.assertEqual(p.read_bytes(),(other/p.name).read_bytes())
        self.assertTrue(self.report["manifest_valid"])
        self.assertTrue(self.report["artifact_hashes_valid"])
        for k in ("trusted","execution_allowed","dispatch_authorized"):
            self.assertFalse(self.report[k])
        manifest=json.loads((self.pack/"manifest.json").read_text())
        self.assertFalse(manifest["runtime_execution"])
        self.assertFalse(manifest["resource_profile"]["network"])
        self.assertFalse(manifest["resource_profile"]["remote_dispatch"])
        self.assertFalse(manifest["resource_profile"]["native_build"])
        with self.assertRaises(FileExistsError):
            assemble(ROOT,self.pack)

    def test_box_and_rational_witness(self):
        data=self.example()
        out=self.result(data)
        self.assertEqual(out["status"],"example-only-positive-index-certified")
        self.assertIsNone(out["witness"])
        data["example_only"]=False
        self.assertEqual(self.result(data)["status"],"conditional-positive-index-certified")
        data["A"][0][1]="1"
        out=self.result(data)
        self.assertEqual(out["status"],"lower-form-index-failure")
        self.assertEqual(out["witness"]["kind"],"rational-parameters")
        self.assertEqual(sum(map(Fraction,out["witness"]["parameters"])),0)

    def test_irrational_event_and_repair(self):
        data=self.example("irrational_failure_example.json")
        out=self.result(data); w=out["witness"]
        self.assertEqual(out["status"],"lower-form-index-failure")
        self.assertEqual(w["kind"],"algebraic-rank-event")
        self.assertEqual(w["positive_index"],0)
        self.assertEqual(list(map(Fraction,w["polynomial_ascending"])),[Fraction(-1,18),0,1])
        a,b=map(Fraction,w["isolating_interval"])
        self.assertTrue(0<=a<b<=1 and a*a<Fraction(1,18)<b*b)
        data["d"]=["1","101/100","101/100"]
        self.assertEqual(self.result(data)["status"],"example-only-positive-index-certified")

    def test_line_rational_failure(self):
        data=self.example("irrational_failure_example.json")
        data["d"]=["1","1","1"]
        data["A"]=[["2","0","0"],["0","2","0"],["0","0","2"]]
        data["B"]=[["0"]*3 for _ in range(3)]
        out=self.result(data)
        self.assertEqual(out["status"],"lower-form-index-failure")
        self.assertEqual(out["witness"],{"kind":"rational-parameters",
                                        "parameters":["0"],"positive_index":0})

    def test_malformed(self):
        for field,value in (("b",True),("b",2),("row",True),("tau","2/2"),
                ("tau",1),("d",["0","1"]),("d",[str(2**129),"1"]),
                ("bounds",[["1","0"]]),("slopes",[["1"]]),("dispatch_authorized",True)):
            x=self.example(); x[field]=value
            self.assertNotEqual(self.call(x).returncode,0,(field,value))
        for raw in (b'{"mode":"affine-row-box","mode":"affine-matrix-line"}',
                    b'{"mode":NaN}',b" "*32769):
            self.assertNotEqual(self.call(raw).returncode,0)

    def test_budget_is_inconclusive(self):
        cmd=("import sys,json; import verify;"
             "def_fail=lambda *a: (_ for _ in ()).throw(OverflowError('simulated cap'));"
             "verify.certify_box=def_fail;"
             "print(json.dumps(verify.verify(sys.stdin.buffer.read())))")
        proc=subprocess.run([sys.executable,"-B","-c",cmd],cwd=self.pack,
                            input=self.raw(self.example()),capture_output=True,timeout=8)
        self.assertEqual(proc.returncode,0,proc.stderr)
        out=json.loads(proc.stdout)
        self.assertEqual(out["status"],"inconclusive-budget")
        self.assertIsNone(out["witness"])
        self.assertFalse(out["dispatch_authorized"])

    def copy_source(self):
        source=self.tmp/"source"
        for rel in PINS:
            target=source/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/rel,target)
        return source

    def test_source_tamper(self):
        source=self.copy_source(); rel=next(iter(PINS))
        with (source/rel).open("ab") as f:
            f.write(b"\n# modified")
        with self.assertRaises(ValueError):
            assemble(source,self.tmp/"bad")
        self.assertFalse((self.tmp/"bad").exists())

    def test_artifact_tamper(self):
        with (self.pack/"verify.py").open("ab") as f:
            f.write(b"\n# modified")
        report=validate_pack(self.pack)
        self.assertFalse(report["artifact_hashes_valid"])
        self.assertFalse(report["execution_allowed"])
        self.assertFalse(report["dispatch_authorized"])

    def test_symlink_rejected(self):
        source=self.copy_source(); rel=next(iter(PINS))
        (source/rel).unlink()
        (source/rel).symlink_to(ROOT/rel)
        with self.assertRaises((OSError,ValueError)):
            assemble(source,self.tmp/"bad")
        self.assertFalse((self.tmp/"bad").exists())


if __name__=="__main__":
    unittest.main()
