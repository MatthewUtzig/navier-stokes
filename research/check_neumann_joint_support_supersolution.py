#!/usr/bin/env python3
"""Nonlinear componentwise inverse majorant from exact joint row support."""
import argparse
import itertools
import json
import sys
import unittest
from fractions import Fraction as F
import check_neumann_exact_operator_support as J

BASE,S,I = J.BASE,J.S,J.I
REFINEMENTS = 2


def refine(V,B,w):
    """Return a robust positive supersolution and its exact numerator bound."""
    r = J.operator_support(V,B,w)
    d = [a-b for a,b in zip(w,r["row_support"])]
    if any(a<=0 for a in d):
        return None
    q = r["q"]
    alpha = max(F(1)/a for a in d)
    x = [alpha*a for a in w]
    row = [alpha*a for a in r["row_support"]]
    K = alpha*r["numerator_norm"]
    if any(a<1+b for a,b in zip(x,row)):
        raise ArithmeticError("initial supersolution invalid")
    history = [K]
    for _ in range(REFINEMENTS):
        y = [1+a for a in row]
        if any(a>b for a,b in zip(y,x)):
            raise ArithmeticError("refinement increased")
        x = y
        s = J.operator_support(V,B,x)
        row,K = s["row_support"],s["numerator_norm"]
        if any(a<1+b for a,b in zip(x,row)) or K>history[-1]:
            raise ArithmeticError("invalid refined supersolution")
        history.append(K)
    defect = max((a-1-b)/c for a,b,c in zip(x,row,w))
    delta = defect/(1-q)
    lower = [max(F(1),a-delta*b) for a,b in zip(x,w)]
    return {"orientation":"right","method":"joint-support-supersolution",
            "weights":w,"square_q":q,"supersolution":x,
            "fixed_point_lower":lower,"fixed_point_weighted_error_upper":delta,
            "inverse_norm_inf_upper":K,"refinement_bounds":history}


def verify(data):
    p = BASE.validate_certificate(data)
    V,B,w = p["matrix"],p["approx_inverse"],p["weights"]
    old = J.verify(data)
    one = [F(1)]*len(B)
    candidates = list(old["candidates"])
    for weights in ([one] if w==one else [one,w]):
        r = refine(V,B,weights)
        if r is not None:
            candidates.append(r)
    best = min(candidates,key=lambda r:r["inverse_norm_inf_upper"]) if candidates else None
    old.update(candidates=candidates,selected=best,
               status=("example-only-invertible" if p["example_only"] else
                       "conditional-invertibility-certified") if best else "inconclusive")
    return old


class Tests(unittest.TestCase):
    def test_strict_improvement(self):
        c = J.fixture()
        r = verify(c)["selected"]
        self.assertEqual(r["method"],"joint-support-supersolution")
        self.assertEqual(r["inverse_norm_inf_upper"],F(18621,725))
        self.assertEqual(r["supersolution"],[F(16579,5800),F(3901,1160)])
        self.assertEqual(r["refinement_bounds"],[F(850,29),F(3147,116),F(18621,725)])
        self.assertLess(r["inverse_norm_inf_upper"],
                        J.verify(c)["selected"]["inverse_norm_inf_upper"])

    def test_uniform_inverse_samples(self):
        p = BASE.validate_certificate(J.fixture())
        V,B = p["matrix"],p["approx_inverse"]
        r = refine(V,B,[F(1),F(1)])
        x = r["supersolution"]
        choices = [[a.lo,(a.lo+a.hi)/2,a.hi] for row in V for a in row]
        for a,b,c,d in itertools.product(*choices):
            A = [[a,b],[c,d]]
            R = [[F(int(i==j))-z for j,z in enumerate(row)]
                 for i,row in enumerate(J.X.mm(A,B))]
            P = J.X.mm(R,R)
            for i,row in enumerate(P):
                self.assertLessEqual(1+sum(abs(z)*v for z,v in zip(row,x)),x[i])
            det = a*d-b*c
            self.assertNotEqual(det,0)
            self.assertLessEqual(max(abs(d)+abs(b),abs(c)+abs(a))/abs(det),
                                 r["inverse_norm_inf_upper"])

    def test_scale_invariance(self):
        p = BASE.validate_certificate(J.fixture())
        V,B = p["matrix"],p["approx_inverse"]
        a = refine(V,B,[F(1),F(1)])
        b = refine(V,B,[F(7),F(7)])
        self.assertEqual(a["supersolution"],b["supersolution"])
        self.assertEqual(a["inverse_norm_inf_upper"],b["inverse_norm_inf_upper"])
        self.assertEqual(a["fixed_point_lower"],b["fixed_point_lower"])

    def test_fixed_point_bracket(self):
        p = BASE.validate_certificate(J.fixture())
        V,B = p["matrix"],p["approx_inverse"]
        r = refine(V,B,[F(1),F(1)])
        y = [F(1),F(1)]
        x = r["supersolution"]
        lower = r["fixed_point_lower"]
        for _ in range(4):
            s = J.operator_support(V,B,y)
            z = [1+a for a in s["row_support"]]
            self.assertTrue(all(a<=b<=c for a,b,c in zip(y,z,x)))
            y = z
        self.assertTrue(all(a<=b for a,b in zip(lower,x)))
        self.assertTrue(all(a-b<=r["fixed_point_weighted_error_upper"]
                            for a,b in zip(x,lower)))

    def test_identity_exact(self):
        r = refine([[I(1),I(0)],[I(0),I(1)]],[[F(1),F(0)],[F(0),F(1)]],[F(1),F(2)])
        self.assertEqual(r["supersolution"],[1,1])
        self.assertEqual(r["fixed_point_lower"],[1,1])
        self.assertEqual(r["inverse_norm_inf_upper"],1)

    def test_singular_rejected(self):
        c = S.fixture([[0,0],[0,1]])
        self.assertEqual(verify(c)["status"],"inconclusive")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate",nargs="?")
    parser.add_argument("--self-test",action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[sys.argv[0]])
    elif args.certificate:
        print(json.dumps(verify(BASE.load_certificate(args.certificate)),default=str,sort_keys=True))
    else:
        parser.error("provide a certificate or --self-test")
