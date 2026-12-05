#!/usr/bin/env python3
"""Opt-in exact signed residual-square Neumann certificate; conditional on input box."""
import argparse
import copy
import importlib.util
import itertools
import json
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

PACK = Path(__file__).resolve().parents[1] / "moana-kernel/packs/navier_stokes/interval_matrix_neumann/verify.py"
SPEC = importlib.util.spec_from_file_location("signed_square_neumann_base", PACK)
BASE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = BASE
SPEC.loader.exec_module(BASE)
I = BASE.Interval


def interval_square(a):
    lo = F(0) if a.lo <= 0 <= a.hi else min(a.lo*a.lo, a.hi*a.hi)
    return I(lo, max(a.lo*a.lo, a.hi*a.hi))


def square(R):
    """Exact entrywise hull of R*R over an independent interval-entry box.

    The two off-diagonal terms k=i and k=j share R_ij. Factor
    them before interval evaluation; all remaining factor groups
    involve disjoint entries. Diagonal self-products use squares.
    """
    n = len(R)
    P = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                a = interval_square(R[i][i])
                a += sum((R[i][k].multiply(R[k][i]) for k in range(n)
                          if k != i), I(F(0)))
            else:
                a = R[i][j].multiply(R[i][i] + R[j][j])
                a += sum((R[i][k].multiply(R[k][j]) for k in range(n)
                          if k != i and k != j), I(F(0)))
            row.append(a)
        P.append(row)
    return P


def mm(A, B):
    n = len(A)
    return [[sum((A[i][k]*B[k][j] for k in range(n)),F(0))
             for j in range(n)] for i in range(n)]


def centered_square(V, B, side):
    """Bound the residual square using the original V-box correlations."""
    n = len(B)
    V0 = [[(a.lo+a.hi)/2 for a in row] for row in V]
    U = [[(a.hi-a.lo)/2 for a in row] for row in V]
    absB = [[abs(a) for a in row] for row in B]
    if side=="right":
        T = mm(V0,B)
        W = mm(U,absB)
    elif side=="left":
        T = mm(B,V0)
        W = mm(absB,U)
    else:
        raise ValueError("invalid residual orientation")
    C = [[F(int(i==j))-T[i][j] for j in range(n)] for i in range(n)]
    C2 = mm(C,C)
    Q = square([[I(-a,a) for a in row] for row in W])
    K = mm(B,C) if side=="right" else mm(C,B)
    P = []
    for i in range(n):
        row = []
        for j in range(n):
            if side=="right":
                # Shared original perturbations in row i combine exactly.
                ell = sum(abs(C[i][a])*W[a][j] for a in range(n) if a!=i)
                ell += sum(abs(C[i][i]*B[b][j]+K[b][j])*U[i][b]
                           for b in range(n))
            else:
                # Shared original perturbations in column j combine exactly.
                ell = sum(W[i][b]*abs(C[b][j]) for b in range(n) if b!=j)
                ell += sum(abs(K[i][a]+B[i][a]*C[j][j])*U[a][j]
                           for a in range(n))
            row.append(I(C2[i][j]-ell,C2[i][j]+ell)+Q[i][j])
        P.append(row)
    return P


def intersection(A, B):
    return [[I(max(a.lo,b.lo),min(a.hi,b.hi)) for a,b in zip(ar,br)]
            for ar,br in zip(A,B)]


def abs_matrix(A):
    return [[a.abs_upper() for a in row] for row in A]


def mv(A, x):
    return [sum((a*b for a,b in zip(row,x)), F(0)) for row in A]


def candidate(R, B, w, side, P=None):
    n = len(B)
    if P is None:
        P = square(R)
    M = abs_matrix(P)
    Mw = mv(M,w)
    d = [a-b for a,b in zip(w,Mw)]
    if any(a <= 0 for a in d):
        return None
    q = max(a/b for a,b in zip(Mw,w))
    S = [[R[i][j] + I(F(int(i==j))) for j in range(n)] for i in range(n)]
    H = abs_matrix(BASE.rational_interval_matrix_product(B,S) if side=="right"
                   else BASE.interval_matrix_product(S,B))
    ones = [F(1)]*n
    b = ones if side=="right" else mv(H,ones)
    alpha = max(a/e for a,e in zip(b,d))
    x = [alpha*a for a in w]
    # Descending supersolution refinement, preserving the strict contraction.
    for _ in range(2):
        x = [a+c for a,c in zip(b,mv(M,x))]
    if any(a < 0 or a < c+e for a,c,e in zip(x,b,mv(M,x))):
        raise ArithmeticError("invalid supersolution")
    bound = max(mv(H,x)) if side=="right" else max(x)
    return {"orientation":side,"weights":w,"square_q":q,"inverse_norm_inf_upper":bound}


def verify(data):
    p = BASE.validate_certificate(data)
    V,B,w = p["matrix"],p["approx_inverse"],p["weights"]
    one = [F(1)]*len(B)
    R = [("right",BASE.identity_minus(BASE.interval_matrix_product(V,B))),
         ("left",BASE.identity_minus(BASE.rational_interval_matrix_product(B,V)))]
    candidates = []
    for side,A in R:
        P = intersection(square(A),centered_square(V,B,side))
        for weights in ([one] if w==one else [one,w]):
            r = candidate(A,B,weights,side,P)
            if r is not None:
                candidates.append(r)
    old = BASE.verify_certificate(data)
    if old["inverse_norm_inf_upper"] is not None:
        candidates.append({"orientation":old["selected_orientation"],"method":"first-power",
                           "inverse_norm_inf_upper":F(old["inverse_norm_inf_upper"])})
    selected = min(candidates,key=lambda c:c["inverse_norm_inf_upper"]) if candidates else None
    return {"matrix_id":p["matrix_id"],"example_only":p["example_only"],
            "status":("example-only-invertible" if p["example_only"] else
                      "conditional-invertibility-certified") if selected else "inconclusive",
            "selected":selected,"candidates":candidates,
            "input_bounds_independently_validated":False,"evidence_hashes_rehashed":False}


def fixture(V, radius=F(0)):
    c = BASE.example_certificate()
    n = len(V)
    c["dimension"] = n
    c["matrix_interval"] = [[{"lower":str(F(a)-radius),"upper":str(F(a)+radius)}
                             for a in row] for row in V]
    c["approx_inverse"] = [[str(int(i==j)) for j in range(n)] for i in range(n)]
    return c


class Tests(unittest.TestCase):
    def test_nilpotent_signed_cancellation(self):
        c = fixture([[0,-1],[1,2]])
        self.assertEqual(BASE.verify_certificate(c)["status"],"inconclusive")
        r = verify(c)
        self.assertEqual(r["selected"]["square_q"],0)
        self.assertEqual(r["selected"]["inverse_norm_inf_upper"],3)

    def test_uncertain_box_exact_samples(self):
        e = F(1,100)
        c = fixture([[0,-1],[1,2]],e)
        self.assertEqual(BASE.verify_certificate(c)["status"],"inconclusive")
        r = verify(c)
        bound = r["selected"]["inverse_norm_inf_upper"]
        self.assertLessEqual(r["selected"]["square_q"],F(301,5000))
        self.assertGreater(bound,3)
        self.assertLess(bound,F(3683,1150))
        for da,db,dc,dd in itertools.product([-e,F(0),e], repeat=4):
            a,b,c_,d = da,-1+db,1+dc,2+dd
            det = a*d-b*c_
            self.assertNotEqual(det,0)
            self.assertLessEqual(max(abs(d)+abs(b),abs(c_)+abs(a))/abs(det),bound)

    def test_singular_and_strict_boundary(self):
        self.assertEqual(verify(fixture([[0,0],[0,2]]))["status"],"inconclusive")
        self.assertEqual(verify(fixture([[0,0],[0,1]]))["status"],"inconclusive")

    def test_square_crosses_zero(self):
        r = interval_square(I(F(-2),F(1)))
        self.assertEqual((r.lo,r.hi),(0,4))

    def test_exact_entrywise_hull_three_by_three(self):
        R = [[I(F(-1),F(2)), I(F(1),F(3)), I(F(-2),F(0))],
             [I(F(-3),F(-1)), I(F(-2),F(1)), I(F(0),F(2))],
             [I(F(1),F(2)), I(F(-1),F(1)), I(F(-1),F(3))]]
        choices = []
        for i in range(3):
            for j in range(3):
                a = R[i][j]
                choices.append([a.lo,a.hi] + ([F(0)] if i==j and a.lo<0<a.hi else []))
        values = [[[] for j in range(3)] for i in range(3)]
        for v in itertools.product(*choices):
            for i in range(3):
                for j in range(3):
                    values[i][j].append(sum(v[3*i+k]*v[3*k+j] for k in range(3)))
        P = square(R)
        for i in range(3):
            for j in range(3):
                self.assertEqual((P[i][j].lo,P[i][j].hi),
                                 (min(values[i][j]),max(values[i][j])))

    def test_original_box_correlation(self):
        e = F(1,100)
        mid = [[F(-1,2),F(1,2)],[F(3,2),F(-1,2)]]
        c = fixture(mid,e)
        c["approx_inverse"] = [["1","1"],["1","-1"]]
        p = BASE.validate_certificate(c)
        V,B = p["matrix"],p["approx_inverse"]
        direct = [BASE.identity_minus(BASE.interval_matrix_product(V,B)),
                  BASE.identity_minus(BASE.rational_interval_matrix_product(B,V))]
        tightened = [intersection(square(R),centered_square(V,B,side))
                     for R,side in zip(direct,("right","left"))]
        self.assertEqual(BASE.interval_norm_inf_upper(square(direct[0])),F(151,1250))
        self.assertEqual(BASE.interval_norm_inf_upper(tightened[0]),F(127,1250))
        bound = verify(c)["selected"]["inverse_norm_inf_upper"]
        for v in itertools.product([-e,F(0),e],repeat=4):
            A = [[mid[i][j]+v[2*i+j] for j in range(2)] for i in range(2)]
            for side,P in zip(("right","left"),tightened):
                T = mm(A,B) if side=="right" else mm(B,A)
                R = [[F(int(i==j))-T[i][j] for j in range(2)] for i in range(2)]
                S = mm(R,R)
                for i in range(2):
                    for j in range(2):
                        self.assertTrue(P[i][j].lo<=S[i][j]<=P[i][j].hi)
            a,b = A[0]
            c_,d = A[1]
            self.assertNotEqual(a*d-b*c_,0)
            self.assertLessEqual(max(abs(d)+abs(b),abs(c_)+abs(a))/abs(a*d-b*c_),bound)

    def test_original_certificate_retained(self):
        c = BASE.example_certificate()
        self.assertLessEqual(verify(c)["selected"]["inverse_norm_inf_upper"],
                             F(BASE.verify_certificate(c)["inverse_norm_inf_upper"]))

    def test_malformed_weight_rejected(self):
        c = fixture([[0,-1],[1,2]])
        c["weights"] = ["0","1"]
        with self.assertRaises(ValueError):
            verify(c)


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
