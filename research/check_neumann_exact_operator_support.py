#!/usr/bin/env python3
"""Exact joint weighted row contraction for small original matrix boxes."""
import argparse
import itertools
import json
import sys
import unittest
from fractions import Fraction as F
import check_neumann_exact_original_box as X

S, BASE, I = X.S, X.BASE, X.I
MAX_DIMENSION = 5


def edge_support(u,v,i,z,Cz,Dz):
    ks = [k for k in range(len(u)) if k!=i]
    uz,vz = sum(a*b for a,b in zip(u,z)),sum(a*b for a,b in zip(v,z))
    p = u[i]*uz + sum(Cz[k]*u[k] for k in ks)
    q = u[i]*vz + v[i]*uz + sum(Cz[k]*v[k] for k in ks)
    h = v[i]*vz
    cuts = sorted({F(-1),F(1)} | {-u[k]/v[k] for k in ks
                                  if v[k] and -1 < -u[k]/v[k] < 1})
    lo,hi = None,None
    for a,b in zip(cuts,cuts[1:]):
        m = (a+b)/2
        signs = {k:1 if u[k]+v[k]*m>=0 else -1 for k in ks}
        dp = sum(Dz[k]*signs[k]*u[k] for k in ks)
        dq = sum(Dz[k]*signs[k]*v[k] for k in ks)
        for s in (-1,1):
            P,Q = p+s*dp,q+s*dq
            ts = [a,b]
            if h and a < -Q/(2*h) < b:
                ts.append(-Q/(2*h))
            vals = [P+Q*t+h*t*t for t in ts]
            if s==-1:
                lo = min(vals) if lo is None else min(lo,*vals)
            else:
                hi = max(vals) if hi is None else max(hi,*vals)
    return lo,hi


def operator_support(V,B,w):
    """Exact sup weighted infinity norm of R^2 and exact numerator norm."""
    n = len(B)
    if not 1<=n<=MAX_DIMENSION:
        raise ValueError("joint support checker requires dimension 1..5")
    if len(w)!=n or any(a<=0 for a in w):
        raise ValueError("positive weights required")
    A = [[(a.lo+a.hi)/2 for a in r] for r in V]
    E = [[(a.hi-a.lo)/2 for a in r] for r in V]
    C = [[F(int(i==j))-a for j,a in enumerate(r)] for i,r in enumerate(X.mm(A,B))]
    N = X.mm(B,[[F(int(i==j))+a for j,a in enumerate(r)] for i,r in enumerate(C)])
    AB = [[abs(a) for a in r] for r in B]
    edges = []
    for i in range(n):
        row = []
        for a in range(n):
            for signs in itertools.product([-1,1],repeat=n-1):
                it = iter(signs)
                x = [F(0) if b==a else next(it)*E[i][b] for b in range(n)]
                u = [C[i][k]-sum(x[b]*B[b][k] for b in range(n)) for k in range(n)]
                v = [-E[i][a]*B[a][k] for k in range(n)]
                row.append((u,v))
        edges.append(row)
    rowmax = [F(0)]*n
    K = F(0)
    # Global sign reversal preserves absolute support.
    for signs in itertools.product([-1,1],repeat=n-1):
        z = [w[0]]+[s*a for s,a in zip(signs,w[1:])]
        Cz = S.mv(C,z)
        Bz = S.mv(B,z)
        Dz = S.mv(E,[abs(a) for a in Bz])
        Nmid,Nrad = S.mv(N,z),S.mv(AB,Dz)
        K = max(K,*[abs(a)+b for a,b in zip(Nmid,Nrad)])
        for i in range(n):
            for u,v in edges[i]:
                lo,hi = edge_support(u,v,i,z,Cz,Dz)
                rowmax[i] = max(rowmax[i],abs(lo),abs(hi))
    return {"q":max(a/b for a,b in zip(rowmax,w)),
            "row_support":rowmax,"numerator_norm":K}


def verify(data):
    p = BASE.validate_certificate(data)
    V,B,w = p["matrix"],p["approx_inverse"],p["weights"]
    if len(B)>MAX_DIMENSION:
        raise ValueError("joint support checker requires dimension 1..5")
    one = [F(1)]*len(B)
    out = X.verify(data)
    results = list(out["candidates"])
    for weights in ([one] if w==one else [one,w]):
        r = operator_support(V,B,weights)
        q = r["q"]
        if q<1:
            results.append({"orientation":"right","method":"joint-operator-support",
                            "weights":weights,"square_q":q,
                            "row_support":r["row_support"],"numerator_norm":r["numerator_norm"],
                            "inverse_norm_inf_upper":r["numerator_norm"]/(min(weights)*(1-q))})
    best = min(results,key=lambda r:r["inverse_norm_inf_upper"]) if results else None
    out.update(selected=best,candidates=results,
               status=("example-only-invertible" if p["example_only"] else
                       "conditional-invertibility-certified") if best else "inconclusive")
    return out


def fixture():
    c = S.fixture([[F(3,22),F(7,44)],[F(7,22),F(-13,44)]],F(1,10))
    c["approx_inverse"] = [["2","3"],["3","-1"]]
    return c


class Tests(unittest.TestCase):
    def test_strict_rescue(self):
        c = fixture()
        p = BASE.validate_certificate(c)
        V,B = p["matrix"],p["approx_inverse"]
        self.assertEqual(X.row_q(X.right_hull(V,B)),F(101,100))
        self.assertEqual(X.row_q(X.left_hull(V,B)),F(553,440))
        self.assertEqual(X.verify(c)["status"],"inconclusive")
        r = verify(c)["selected"]
        self.assertEqual(r["square_q"],F(71,100))
        self.assertEqual(r["row_support"],[F(3,5),F(71,100)])
        self.assertEqual(r["numerator_norm"],F(17,2))
        self.assertEqual(r["inverse_norm_inf_upper"],F(850,29))
        choices = [[a.lo,(a.lo+a.hi)/2,a.hi] for row in V for a in row]
        for a,b,c_,d in itertools.product(*choices):
            det = a*d-b*c_
            self.assertNotEqual(det,0)
            self.assertLessEqual(max(abs(d)+abs(b),abs(c_)+abs(a))/abs(det),
                                 r["inverse_norm_inf_upper"])

    def test_weighted_samples_and_scaling(self):
        p = BASE.validate_certificate(fixture())
        V,B = p["matrix"],p["approx_inverse"]
        w = [F(2),F(3)]
        r = operator_support(V,B,w)
        scaled = operator_support(V,B,[7*a for a in w])
        self.assertEqual(scaled["q"],r["q"])
        self.assertEqual(scaled["numerator_norm"],7*r["numerator_norm"])
        choices = [[a.lo,(a.lo+a.hi)/2,a.hi] for row in V for a in row]
        for xs in itertools.product(*choices):
            A = [list(xs[:2]),list(xs[2:])]
            R = [[F(int(i==j))-a for j,a in enumerate(row)]
                 for i,row in enumerate(X.mm(A,B))]
            P = X.mm(R,R)
            N = X.mm(B,[[F(int(i==j))+a for j,a in enumerate(row)] for i,row in enumerate(R)])
            for i in range(2):
                self.assertLessEqual(sum(abs(a)*b for a,b in zip(P[i],w)),r["row_support"][i])
                self.assertLessEqual(sum(abs(a)*b for a,b in zip(N[i],w)),r["numerator_norm"])

    def test_degenerate_exact_norm(self):
        V = [[I(2),I(1)],[I(-1),I(3)]]
        B = [[F(2),F(1)],[F(0),F(1)]]
        w = [F(2),F(3)]
        R = [[F(int(i==j))-a for j,a in enumerate(row)]
             for i,row in enumerate(X.mm([[a.lo for a in row] for row in V],B))]
        P = X.mm(R,R)
        r = operator_support(V,B,w)
        self.assertEqual(r["q"],max(sum(abs(a)*b for a,b in zip(row,w))/w[i]
                                     for i,row in enumerate(P)))

    def test_three_dimensional_containment(self):
        V = [[I(-1,2),I(0,1),I(1)],[I(-2,1),I(2),I(0,1)],[I(1,2),I(-1,0),I(1,2)]]
        B = [[F(1),F(2),F(0)],[F(0),F(-1),F(1)],[F(1),F(0),F(2)]]
        w = [F(1),F(2),F(3)]
        r = operator_support(V,B,w)
        P = X.right_hull(V,B)
        for i,row in enumerate(P):
            self.assertLessEqual(r["row_support"][i],sum(a.abs_upper()*b for a,b in zip(row,w)))
        for xs in itertools.product(*[[a.lo,a.hi] for row in V for a in row]):
            A = [list(xs[3*i:3*i+3]) for i in range(3)]
            R = [[F(int(i==j))-a for j,a in enumerate(row)]
                 for i,row in enumerate(X.mm(A,B))]
            Q = X.mm(R,R)
            for i,row in enumerate(Q):
                self.assertLessEqual(sum(abs(a)*b for a,b in zip(row,w)),r["row_support"][i])

    def test_singular_and_boundary(self):
        self.assertEqual(verify(S.fixture([[0,0],[0,1]]))["status"],"inconclusive")

    def test_prior_retained_and_limits(self):
        c = X.fixture()
        self.assertLessEqual(verify(c)["selected"]["inverse_norm_inf_upper"],
                             X.verify(c)["selected"]["inverse_norm_inf_upper"])
        with self.assertRaises(ValueError):
            operator_support([[I(1)]],[[F(1)]],[F(0)])
        with self.assertRaises(ValueError):
            operator_support([[I(0)]*6 for _ in range(6)],[[F(0)]*6 for _ in range(6)],[F(1)]*6)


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
