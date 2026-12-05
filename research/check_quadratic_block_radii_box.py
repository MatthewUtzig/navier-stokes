#!/usr/bin/env python3
"""Exact arithmetic for the conditional quadratic block radii-box theorem."""
import argparse
import copy
import json
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

MAX_DIMENSION=16
MAX_BYTES=64*1024
MAX_RATIONAL_CHARS=128


def keys(obj, required, optional=()):
    if not isinstance(obj,dict) or not set(required)<=set(obj)<=set(required)|set(optional):
        raise ValueError("unexpected or missing fields")


def rat(x,positive=False):
    if not isinstance(x,str) or not x or len(x)>MAX_RATIONAL_CHARS:
        raise ValueError("expected bounded canonical rational string")
    try:
        t=F(x)
    except (ValueError,ZeroDivisionError) as e:
        raise ValueError("invalid rational") from e
    if str(t)!=x or t<0 or (positive and t<=0):
        raise ValueError("noncanonical or inadmissible rational")
    return t


def vec(x,n,positive=False):
    if not isinstance(x,list) or len(x)!=n:
        raise ValueError("wrong vector dimension")
    return [rat(t,positive) for t in x]


def mat(x,n):
    if not isinstance(x,list) or len(x)!=n:
        raise ValueError("wrong matrix dimension")
    return [vec(row,n) for row in x]


def tensor(x,n):
    if not isinstance(x,list) or len(x)!=n:
        raise ValueError("wrong tensor dimension")
    return [mat(block,n) for block in x]


def strict_object(pairs):
    out={}
    for k,v in pairs:
        if k in out:
            raise ValueError("duplicate JSON key: "+k)
        out[k]=v
    return out


def reject_constant(x):
    raise ValueError("nonstandard numeric token: "+x)


def parse(raw):
    if len(raw)>MAX_BYTES:
        raise ValueError("input too large")
    return json.loads(raw.decode("utf-8"),object_pairs_hook=strict_object,
                      parse_constant=reject_constant)


def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),F(0))


def verify(data):
    keys(data,["schema_version","dimension","y","M","C","radii","weights","example_only"],["nonzero_witness"])
    if data["schema_version"]!="ns.quadratic-block-radii-box.v1":
        raise ValueError("unsupported schema")
    n=data["dimension"]
    if type(n) is not int or not 1<=n<=MAX_DIMENSION:
        raise ValueError("dimension outside limits")
    if type(data["example_only"]) is not bool:
        raise ValueError("example_only must be Boolean")
    y,M,C=vec(data["y"],n),mat(data["M"],n),tensor(data["C"],n)
    r,w=vec(data["radii"],n,True),vec(data["weights"],n,True)
    S=[y[i]+dot(M[i],r)+sum((C[i][j][k]*r[j]*r[k]
                            for j in range(n) for k in range(n)),F(0))
       for i in range(n)]
    D=[[M[i][j]+sum(((C[i][j][k]+C[i][k][j])*r[k]
                     for k in range(n)),F(0)) for j in range(n)] for i in range(n)]
    q=max(dot(D[i],w)/w[i] for i in range(n))
    q_radius=max(dot(D[i],r)/r[i] for i in range(n))
    invariant=all(s<=t for s,t in zip(S,r))
    contraction=q<1
    passed=invariant and contraction
    margin=None
    if "nonzero_witness" in data:
        z=data["nonzero_witness"]
        keys(z,["center_abs_lower","functional_block_norm_upper"])
        margin=rat(z["center_abs_lower"])-dot(vec(z["functional_block_norm_upper"],n),r)
    return {
        "status":("example-only-arithmetic-pass" if data["example_only"] else
                  "conditional-arithmetic-pass") if passed else "inconclusive",
        "invariance_verified":invariant,"contraction_verified":contraction,
        "radii_slacks":[t-s for s,t in zip(S,r)],
        "derivative_majorant":D,"contraction_q":q,"radius_norm_q":q_radius,
        "nonzero_margin":margin,
        "nonzero_witness_arithmetic_pass":passed and margin is not None and margin>0,
        "operator_bounds_independently_verified":False,
        "preconditioner_injectivity_verified":False,
        "pde_root_verified":False,
    }


def example():
    return {
        "schema_version":"ns.quadratic-block-radii-box.v1",
        "dimension":2,"y":["1/4","1/2"],"M":[["0","0"],["0","0"]],
        "C":[[["0","0"],["0","3/4"]],[["0","0"],["0","0"]]],
        "radii":["1","1"],"weights":["2","1"],"example_only":True,
    }


class Checks(unittest.TestCase):
    def test_triangular_pass(self):
        r=verify(example())
        self.assertEqual(r["status"],"example-only-arithmetic-pass")
        self.assertEqual(r["contraction_q"],F(3,4))
        self.assertEqual(r["radius_norm_q"],F(3,2))
        self.assertEqual(r["radii_slacks"],[0,F(1,2)])
        self.assertFalse(r["pde_root_verified"])

    def test_radius_norm_fails(self):
        c=example()
        c["weights"]=c["radii"]
        self.assertEqual(verify(c)["status"],"inconclusive")

    def test_boundary_contraction_fails(self):
        c=example()
        c["weights"]=["3/2","1"]
        self.assertEqual(verify(c)["contraction_q"],1)
        self.assertFalse(verify(c)["contraction_verified"])

    def test_invariance_failure(self):
        c=example()
        c["y"][0]="1/2"
        self.assertFalse(verify(c)["invariance_verified"])

    def test_nonsymmetric_bilinear_majorant(self):
        c=example()
        c["C"][0]=[["0","1/8"],["1/4","0"]]
        d=verify(c)["derivative_majorant"][0]
        self.assertEqual(d,[F(3,8),F(3,8)])

    def test_nonzero_witness(self):
        c=example()
        c["nonzero_witness"]={"center_abs_lower":"2","functional_block_norm_upper":["1","0"]}
        self.assertTrue(verify(c)["nonzero_witness_arithmetic_pass"])
        c["nonzero_witness"]["center_abs_lower"]="1"
        self.assertFalse(verify(c)["nonzero_witness_arithmetic_pass"])

    def test_nonzero_not_implied_when_inconclusive(self):
        c=example()
        c["weights"]=["1","1"]
        c["nonzero_witness"]={"center_abs_lower":"2","functional_block_norm_upper":["1","0"]}
        self.assertFalse(verify(c)["nonzero_witness_arithmetic_pass"])

    def test_malformed_rationals(self):
        for x in ["2/4","-1",0,True,"0.1"]:
            c=example()
            c["M"][0][0]=x
            with self.assertRaises(ValueError):
                verify(c)

    def test_bad_dimension_and_weights(self):
        for k,v in [("dimension",True),("dimension",17),("weights",["0","1"])]:
            c=example()
            c[k]=v
            with self.assertRaises(ValueError):
                verify(c)

    def test_duplicate_keys_and_nonstandard_number(self):
        for raw in [b'{"a":1,"a":2}',b'{"a":NaN}']:
            with self.assertRaises(ValueError):
                parse(raw)

    def test_non_example_still_conditional(self):
        c=example()
        c["example_only"]=False
        r=verify(c)
        self.assertEqual(r["status"],"conditional-arithmetic-pass")
        self.assertFalse(r["operator_bounds_independently_verified"])
        self.assertFalse(r["preconditioner_injectivity_verified"])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("certificate",nargs="?")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        unittest.main(argv=[sys.argv[0]])
        return
    if not a.certificate:
        p.error("certificate or --self-test required")
    try:
        with Path(a.certificate).open("rb") as f:
            raw=f.read(MAX_BYTES+1)
        result=verify(parse(raw))
    except (OSError,ValueError,UnicodeError) as e:
        p.exit(2,f"Rejected: {e}\n")
    print(json.dumps(result,default=str,sort_keys=True,indent=2))
    sys.exit(0 if result["invariance_verified"] and result["contraction_verified"] else 2)


if __name__=="__main__":
    main()
