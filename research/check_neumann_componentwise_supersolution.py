#!/usr/bin/env python3
"""Opt-in exact componentwise refinement of the existing interval Neumann pack."""
import argparse
import copy
import importlib.util
import json
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

PACK = Path(__file__).resolve().parents[1] / "moana-kernel" / "packs" / "navier_stokes" / "interval_matrix_neumann" / "verify.py"
SPEC = importlib.util.spec_from_file_location("componentwise_neumann_base", PACK)
assert SPEC is not None and SPEC.loader is not None
BASE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = BASE
SPEC.loader.exec_module(BASE)


def matvec(M, x):
    return [sum((a*b for a,b in zip(row,x)), F(0)) for row in M]


def candidate(residual, B, weights, orientation, refinements=2):
    """Inputs are parsed exact data; returns None for failed contraction."""
    n = len(B)
    if type(refinements) is not int or not 1 <= refinements <= 4:
        raise ValueError("refinements must be an integer in [1,4]")
    if orientation not in ("left","right"):
        raise ValueError("invalid orientation")
    if not n or len(residual)!=n or len(weights)!=n:
        raise ValueError("dimension mismatch")
    if any(len(row)!=n for row in residual) or any(len(row)!=n for row in B):
        raise ValueError("non-square matrix")
    if any(w<=0 for w in weights):
        raise ValueError("nonpositive weights")
    M = [[e.abs_upper() for e in row] for row in residual]
    Mw = matvec(M,weights)
    d = [w-v for w,v in zip(weights,Mw)]
    if any(t<=0 for t in d):
        return None
    q = max(v/w for v,w in zip(Mw,weights))
    absB = [[abs(e) for e in row] for row in B]
    one = [F(1)]*n
    b = one if orientation=="right" else matvec(absB,one)
    alpha = max(v/t for v,t in zip(b,d))
    x = [alpha*w for w in weights]
    history = []
    for _ in range(refinements):
        new = [v+t for v,t in zip(b,matvec(M,x))]
        if any(t<0 or t>u for t,u in zip(new,x)):
            raise ArithmeticError("supersolution invariant failed")
        x = new
        bound = max(matvec(absB,x)) if orientation=="right" else max(x)
        history.append(bound)
    if any(v+t>u for v,t,u in zip(b,matvec(M,x),x)):
        raise ArithmeticError("final supersolution check failed")
    old = max(matvec(absB,one))*(1+max(weights)/min(weights)*q/(1-q))
    if history[-1]>old:
        raise ArithmeticError("dominance invariant failed")
    return {"orientation":orientation,"weights":weights,"q":q,
            "supersolution":x,"bound":history[-1],"history":history,
            "previous_weighted_bound":old}


def verify(data, refinements=2):
    p = BASE.validate_certificate(data)
    V,B,w = p["matrix"],p["approx_inverse"],p["weights"]
    n = p["dimension"]
    choices = [[F(1)]*n]
    if w!=choices[0]:
        choices.append(w)
    residuals = [("right",BASE.identity_minus(BASE.interval_matrix_product(V,B))),
                 ("left",BASE.identity_minus(BASE.rational_interval_matrix_product(B,V)))]
    results = []
    for orientation,residual in residuals:
        for weights in choices:
            r = candidate(residual,B,weights,orientation,refinements)
            if r is not None:
                results.append(r)
    selected = min(results,key=lambda r:r["bound"]) if results else None
    return {"matrix_id":p["matrix_id"],"example_only":p["example_only"],
            "status":("example-only-invertible" if p["example_only"] else
                      "conditional-invertibility-certified") if selected else "inconclusive",
            "selected":selected,"candidates":results,
            "input_bounds_independently_validated":False,
            "evidence_hashes_rehashed":False}


def point_matrix(cert,V,B):
    cert = copy.deepcopy(cert)
    cert["dimension"]=len(V)
    cert["matrix_interval"]=[[{"lower":str(F(v)),"upper":str(F(v))}
                              for v in row] for row in V]
    cert["approx_inverse"]=[[str(F(v)) for v in row] for row in B]
    return cert


class Checks(unittest.TestCase):
    def test_base_box_dominance(self):
        c=BASE.example_certificate()
        r=verify(c)
        self.assertEqual(r["status"],"example-only-invertible")
        self.assertLessEqual(r["selected"]["bound"], F(BASE.verify_certificate(c)["inverse_norm_inf_upper"]))
        self.assertFalse(r["input_bounds_independently_validated"])

    def test_nilpotent_exact_inverse_norm(self):
        c=point_matrix(BASE.example_certificate(),[[10,0],[0,F(1,10)]],[[F(1,10),1],[0,10]])
        r=verify(c)
        self.assertEqual(r["selected"]["orientation"],"left")
        self.assertEqual(r["selected"]["bound"],10)
        self.assertEqual(r["selected"]["previous_weighted_bound"],F(100,9))

    def test_weighted_nonnormal(self):
        c=point_matrix(BASE.example_certificate(),[[1,0],[0,1]],[[1,F(-11,10)],[F(-1,100),1]])
        c["weights"]=["10","1"]
        r=verify(c,4)
        self.assertTrue(r["candidates"])
        self.assertLess(r["selected"]["bound"],F(BASE.verify_certificate(c)["inverse_norm_inf_upper"]))
        self.assertGreaterEqual(r["selected"]["bound"],1)

    def test_exact_zero_residual(self):
        c=point_matrix(BASE.example_certificate(),[[2,1],[1,1]],[[1,-1],[-1,2]])
        r=verify(c)
        self.assertEqual(r["selected"]["bound"],3)

    def test_singular_box_inconclusive(self):
        c=BASE.example_certificate()
        c["dimension"]=1
        c["matrix_interval"]=[[{"lower":"0","upper":"2"}]]
        c["approx_inverse"]=[["1"]]
        r=verify(c)
        self.assertEqual(r["status"],"inconclusive")
        self.assertIsNone(r["selected"])

    def test_singular_approximation(self):
        c=BASE.example_certificate()
        c["approx_inverse"]=[["0","0"],["0","0"]]
        self.assertIsNone(verify(c)["selected"])

    def test_monotone_refinement(self):
        c=BASE.example_certificate()
        r=verify(c,4)
        for item in r["candidates"]:
            self.assertTrue(all(a>=b for a,b in zip(item["history"],item["history"][1:])))

    def test_nonpositive_weights_rejected(self):
        c=BASE.example_certificate()
        c["weights"]=["1","0"]
        with self.assertRaises(ValueError):
            verify(c)

    def test_bounds_refinement_limit(self):
        for k in [0,5,True]:
            with self.assertRaises(ValueError):
                verify(BASE.example_certificate(),k)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("certificate",nargs="?")
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--refinements",type=int,default=2)
    args=p.parse_args()
    if args.self_test:
        unittest.main(argv=[sys.argv[0]])
        return
    if not args.certificate:
        p.error("certificate or --self-test required")
    try:
        result=verify(BASE.load_certificate(args.certificate),args.refinements)
    except (ValueError,OSError,ArithmeticError) as exc:
        p.exit(2,f"Rejected: {exc}\n")
    print(json.dumps(result,default=str,sort_keys=True,indent=2))
    sys.exit(0 if result["selected"] else 2)


if __name__=="__main__":
    main()
