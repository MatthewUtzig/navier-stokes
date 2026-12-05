#!/usr/bin/env python3
"""Exact original-matrix-box squared residual hull for small dimensions."""
import argparse
import itertools
import json
import sys
import unittest
from fractions import Fraction as F
import check_neumann_signed_square as S

BASE, I = S.BASE, S.I
MAX_EXACT_DIMENSION = 6


def transpose(A):
    return [list(c) for c in zip(*A)]


def mm(A,B):
    return [[sum((a*b for a,b in zip(r,c)),F(0)) for c in zip(*B)] for r in A]


def edge_range(u,v,i,j,C,D):
    """Exact min/max of the conditional lower/upper envelope on t in [-1,1]."""
    n = len(u)
    ks = [k for k in range(n) if k != i]
    p = u[i]*u[j] + sum(C[k][j]*u[k] for k in ks)
    q = u[i]*v[j] + v[i]*u[j] + sum(C[k][j]*v[k] for k in ks)
    h = v[i]*v[j]
    cuts = sorted({F(-1),F(1)} | {-u[k]/v[k] for k in ks
                                  if v[k] and -1 < -u[k]/v[k] < 1})
    low, high = None, None
    for a,b in zip(cuts,cuts[1:]):
        mid = (a+b)/2
        signs = {k: (1 if u[k]+v[k]*mid >= 0 else -1) for k in ks}
        dp = sum(D[k][j]*signs[k]*u[k] for k in ks)
        dq = sum(D[k][j]*signs[k]*v[k] for k in ks)
        for s in (-1,1):
            P,Q = p+s*dp,q+s*dq
            ts = [a,b]
            if h and a < -Q/(2*h) < b:
                ts.append(-Q/(2*h))
            values = [P+Q*t+h*t*t for t in ts]
            if s == -1:
                z = min(values)
                low = z if low is None else min(low,z)
            else:
                z = max(values)
                high = z if high is None else max(high,z)
    return low,high


def right_hull(V,B):
    """Exact scalar hulls of (I-VB)^2, V in independent input box."""
    n = len(B)
    if not 1 <= n <= MAX_EXACT_DIMENSION:
        raise ValueError("exact edge hull requires dimension 1..6")
    A = [[(a.lo+a.hi)/2 for a in r] for r in V]
    E = [[(a.hi-a.lo)/2 for a in r] for r in V]
    C = [[F(int(i==j))-x for j,x in enumerate(r)] for i,r in enumerate(mm(A,B))]
    D = mm(E,[[abs(x) for x in r] for r in B])
    result = []
    for i in range(n):
        edges = []
        for a in range(n):
            for signs in itertools.product([-1,1],repeat=n-1):
                it = iter(signs)
                x = [F(0) if b==a else next(it)*E[i][b] for b in range(n)]
                u = [C[i][k]-sum(x[b]*B[b][k] for b in range(n)) for k in range(n)]
                v = [-E[i][a]*B[a][k] for k in range(n)]
                edges.append((u,v))
        row = []
        for j in range(n):
            bounds = [edge_range(u,v,i,j,C,D) for u,v in edges]
            row.append(I(min(a for a,b in bounds),max(b for a,b in bounds)))
        result.append(row)
    return result


def left_hull(V,B):
    return transpose(right_hull(transpose(V),transpose(B)))


def bound_from_hull(R,P,B,w,side):
    n = len(B)
    M = S.abs_matrix(P)
    Mw = S.mv(M,w)
    d = [a-b for a,b in zip(w,Mw)]
    if any(a <= 0 for a in d):
        return None
    T = [[R[i][j]+I(F(int(i==j))) for j in range(n)] for i in range(n)]
    H = S.abs_matrix(BASE.rational_interval_matrix_product(B,T) if side=="right"
                     else BASE.interval_matrix_product(T,B))
    one = [F(1)]*n
    b = one if side=="right" else S.mv(H,one)
    alpha = max(a/e for a,e in zip(b,d))
    x = [alpha*a for a in w]
    for _ in range(2):
        x = [a+c for a,c in zip(b,S.mv(M,x))]
    if any(a<0 or a<c+e for a,c,e in zip(x,b,S.mv(M,x))):
        raise ArithmeticError("invalid supersolution")
    return {"orientation":side,"method":"exact-original-box-edge-hull","weights":w,
            "square_q":max(a/b for a,b in zip(Mw,w)),
            "inverse_norm_inf_upper":max(S.mv(H,x)) if side=="right" else max(x)}


def verify(data):
    p = BASE.validate_certificate(data)
    V,B,w = p["matrix"],p["approx_inverse"],p["weights"]
    one = [F(1)]*len(B)
    R = [("right",BASE.identity_minus(BASE.interval_matrix_product(V,B)),right_hull(V,B)),
         ("left",BASE.identity_minus(BASE.rational_interval_matrix_product(B,V)),left_hull(V,B))]
    results = [r for side,A,P in R for weights in ([one] if w==one else [one,w])
               if (r:=bound_from_hull(A,P,B,weights,side)) is not None]
    old = BASE.verify_certificate(data)
    if old["inverse_norm_inf_upper"] is not None:
        results.append({"orientation":old["selected_orientation"],"method":"first-power",
                        "inverse_norm_inf_upper":F(old["inverse_norm_inf_upper"])})
    selected = min(results,key=lambda c:c["inverse_norm_inf_upper"]) if results else None
    return {"matrix_id":p["matrix_id"],"example_only":p["example_only"],
            "status":("example-only-invertible" if p["example_only"] else
                      "conditional-invertibility-certified") if selected else "inconclusive",
            "selected":selected,"candidates":results,
            "input_bounds_independently_validated":False,"evidence_hashes_rehashed":False}


def fixture():
    c = S.fixture([[F(-1,16),F(7,8)],[F(1,4),F(1,2)]],F(1,9))
    c["approx_inverse"] = [["-2","2"],["1","1"]]
    return c


def row_q(P):
    return max(sum(a.abs_upper() for a in r) for r in P)


class Tests(unittest.TestCase):
    def test_strict_rescue(self):
        c = fixture()
        self.assertEqual(S.verify(c)["status"],"inconclusive")
        p = BASE.validate_certificate(c)
        V,B = p["matrix"],p["approx_inverse"]
        P = right_hull(V,B)
        self.assertEqual(row_q(P),F(35,36))
        expected = [[(F(-113,324),F(43,108)),(F(-31,54),F(2209,5184))],
                    [(F(-4,27),F(25,324)),(F(-113,324),F(121,324))]]
        self.assertEqual([[(a.lo,a.hi) for a in r] for r in P],expected)
        r = verify(c)["selected"]
        self.assertIsNotNone(r)
        self.assertLess(r["square_q"],1)
        bound = r["inverse_norm_inf_upper"]
        choices = [[a.lo,(a.lo+a.hi)/2,a.hi] for row in V for a in row]
        for a,b,c_,d in itertools.product(*choices):
            det = a*d-b*c_
            self.assertNotEqual(det,0)
            self.assertLessEqual(max(abs(d)+abs(b),abs(c_)+abs(a))/abs(det),bound)

    def test_nonvertex_square_minimum(self):
        a = right_hull([[I(-1,3)]],[[F(1)]])[0][0]
        self.assertEqual((a.lo,a.hi),(0,4))

    def test_interior_edge_maximum(self):
        p = BASE.validate_certificate(fixture())
        V,B = p["matrix"],p["approx_inverse"]
        # Extremal upper endpoint exceeds every full-box vertex value.
        vals = []
        for xs in itertools.product(*[[a.lo,a.hi] for row in V for a in row]):
            R = [[F(int(i==j))-v for j,v in enumerate(r)]
                 for i,r in enumerate(mm([list(xs[:2]),list(xs[2:])],B))]
            vals.append(mm(R,R)[0][1])
        self.assertGreater(right_hull(V,B)[0][1].hi,max(vals))

    def test_three_dimensional_samples(self):
        V = [[I(-1,2),I(1,2),I(-2,-1)],[I(0,2),I(-1,1),I(1)],
             [I(-2,1),I(0,1),I(2,3)]]
        B = [[F(1),F(-2),F(0)],[F(2),F(1),F(-1)],[F(0),F(1),F(1)]]
        for side,P in [("right",right_hull(V,B)),("left",left_hull(V,B))]:
            # Exact hull cannot be wider than the grouped independent-R hull.
            Rbox = BASE.identity_minus(BASE.interval_matrix_product(V,B) if side=="right"
                                       else BASE.rational_interval_matrix_product(B,V))
            G = S.square(Rbox)
            for i in range(3):
                for j in range(3):
                    self.assertLessEqual(G[i][j].lo,P[i][j].lo)
                    self.assertLessEqual(P[i][j].hi,G[i][j].hi)
            for xs in itertools.product(*[[a.lo,a.hi] for row in V for a in row]):
                A = [list(xs[3*i:3*i+3]) for i in range(3)]
                R = [[F(int(i==j))-v for j,v in enumerate(r)]
                     for i,r in enumerate(mm(A,B) if side=="right" else mm(B,A))]
                Q = mm(R,R)
                for i in range(3):
                    for j in range(3):
                        self.assertLessEqual(P[i][j].lo,Q[i][j])
                        self.assertLessEqual(Q[i][j],P[i][j].hi)

    def test_singular_rejected(self):
        self.assertEqual(verify(S.fixture([[0,0],[0,1]]))["status"],"inconclusive")

    def test_degenerate_and_cap(self):
        V = [[I(1),I(0)],[I(0),I(1)]]
        B = [[F(1),F(0)],[F(0),F(1)]]
        self.assertEqual(row_q(right_hull(V,B)),0)
        with self.assertRaises(ValueError):
            right_hull([[I(0)]*7 for _ in range(7)],[[F(0)]*7 for _ in range(7)])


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
