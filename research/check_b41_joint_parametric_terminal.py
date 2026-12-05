#!/usr/bin/env python3
"""Joint exact symbolic root-form, Bernstein margin and terminal reference."""
from fractions import Fraction as F
from itertools import product
import importlib.util
from pathlib import Path
import unittest
from check_b41_terminal_margin import mat, mm, tr, positive_pivots
from check_b41_gauge_terminal_margin import gauge_terminal_margin

PACK = (Path(__file__).resolve().parents[1] / "moana-kernel" / "packs"
        / "navier_stokes" / "b41_gauge_identity" / "verify.py")
spec = importlib.util.spec_from_file_location("b41_gauge_pack", PACK)
gauge = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gauge)


def psd(A):
    if A != tr(A):
        return False
    W = [row[:] for row in A]
    for j in range(len(W)):
        v = W[j][j]
        if v < 0:
            return False
        if v == 0:
            if any(W[i][j] for i in range(j+1,len(W))):
                return False
            continue
        for i in range(j+1,len(W)):
            for h in range(j+1,len(W)):
                W[i][h] -= W[i][j]*W[j][h]/v
    return True


def bernstein_factor(alpha, s, t):
    if s == t and s >= 0:
        return F(int(alpha[s] == 2))
    out = F(1)
    for i in (s,t):
        if i >= 0:
            out *= F(alpha[i],2)
    return out


def receipt(data,L,N,M):
    n,m,p,E,G,Y = gauge.parse(data)
    if n > 8 or m > 12 or p > 3:
        raise ValueError("joint reference dimension cap exceeded")
    identity = gauge.verify(data)
    if identity["status"] != "CERTIFIED_IDENTITY":
        raise ValueError("symbolic gauge identity not certified")
    a = data["slaved_dimension"]
    k = a-len(E)
    if len(L)!=a:
        raise ValueError("inconsistent slaved dimension")
    L,N,M = mat(L,a,n-a),mat(N,n,k),mat(M,k,k)
    terminal = gauge_terminal_margin(L,N,M,E)
    if k == 0:
        return dict(terminal,bernstein_coefficients_checked=0,
                    parameterization_provenance_verified=False,
                    full_certificate_verified=False)
    positive_pivots(M)
    projected = {}
    for s in range(-1,p):
        for t in range(s,p):
            A = []
            for i in range(n):
                row = []
                for j in range(n):
                    loss = sum((Y.get((i,h,s),F(0))*Y.get((j,h,t),F(0))
                        + (Y.get((i,h,t),F(0))*Y.get((j,h,s),F(0))
                           if s!=t else F(0)) for h in range(m)),F(0))
                    row.append(G.get((min(i,j),max(i,j),s,t),F(0))-loss)
                A.append(row)
            projected[s,t] = mm(mm(tr(N),A),N)
    checked = 0
    for alpha in product(range(3),repeat=p):
        B = [[sum((bernstein_factor(alpha,s,t)*A[i][j]
                for (s,t),A in projected.items()),F(0))-M[i][j]
                for j in range(k)] for i in range(k)]
        if not psd(B):
            raise ValueError("inconclusive Bernstein coefficient margin")
        checked += 1
    return dict(terminal,bernstein_coefficients_checked=checked,
                parameterization_provenance_verified=False,
                full_certificate_verified=False)


def fixture(coeff=(1,1,-1)):
    # H=c*J^T J and G=H+YY^T, with shared affine parameters.
    J=[F(1),F(0),F(-1,2)]
    U=[F(1),F(1),F(2)]
    V=[F(1),F(-1),F(0)]
    y=[U,V]
    front=[]
    for z,(s,t) in enumerate([(-1,-1),(-1,0),(0,0)]):
        for i in range(3):
            for j in range(i,3):
                v=F(coeff[z])*J[i]*J[j]+y[s+1][i]*y[t+1][j]
                if s!=t:
                    v+=y[t+1][i]*y[s+1][j]
                if v:
                    front.append([i,j,s,t,str(v)])
    return {"schema":gauge.SCHEMA,"dimension":3,"slaved_dimension":2,
        "column_count":1,"parameter_count":1,"gauge_indices":[1],
        "front_gain_terms":front,"column_terms":
        [[i,0,s,str(y[s+1][i])] for i in range(3) for s in (-1,0)
         if y[s+1][i]]}


class JointTests(unittest.TestCase):
    def call(self,data,M=(("9/4",),)):
        return receipt(data,[["1/2"],[9]],[[2],[100],[1]],M)

    def test_joint_correlated_margin(self):
        o=self.call(fixture())
        self.assertEqual(o["slaved_margin"],[[F(1)]])
        self.assertEqual(o["bernstein_coefficients_checked"],3)
        self.assertFalse(o["full_certificate_verified"])

    def test_interior_negative(self):
        with self.assertRaisesRegex(ValueError,"Bernstein"):
            self.call(fixture((1,-8,8)))

    def test_overshoot(self):
        with self.assertRaisesRegex(ValueError,"Bernstein"):
            self.call(fixture(),[[3]])

    def test_wrong_gauge(self):
        d=fixture()
        d["front_gain_terms"].append([1,2,0,0,"1"])
        with self.assertRaisesRegex(ValueError,"gauge"):
            self.call(d)

    def test_semidefinite_elimination(self):
        self.assertTrue(psd([[F(0),F(0)],[F(0),F(2)]]))
        self.assertFalse(psd([[F(0),F(1)],[F(1),F(2)]]))
        self.assertTrue(psd([[F(1),F(1)],[F(1),F(1)]]))

    def test_mixed_bernstein(self):
        self.assertEqual(bernstein_factor((1,2),0,1),F(1,2))
        self.assertEqual(bernstein_factor((1,2),0,0),0)
        self.assertEqual(bernstein_factor((1,2),1,1),1)


if __name__=="__main__":
    unittest.main(verbosity=2)
