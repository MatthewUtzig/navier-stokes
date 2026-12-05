"""Exact automatic quantitative D-metric slack from a signed B.41 margin."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import unittest

from check_b41_selected_column_signed_ldl import (
    positive_ldl, bounded, signed_margin_matrix, point_case, determinant_direct,
)
from check_b41_basis_free_terminal_metric import terminal_metric


def inverse_spd(s):
    n=len(s)
    if not 1<=n<=24 or any(len(row)!=n for row in s):
        raise ValueError("invalid inverse dimensions")
    if any(s[i][j]!=s[j][i] for i in range(n) for j in range(n)):
        raise ValueError("asymmetric matrix")
    if not positive_ldl(s)[0]:
        raise ValueError("nonpositive inverse input")
    a=[[bounded(F(x)) for x in row]+[F(i==j) for j in range(n)]
       for i,row in enumerate(s)]
    for i in range(n):
        p=a[i][i]
        if p<=0:
            raise ValueError("nonpositive inverse pivot")
        a[i]=[bounded(x/p) for x in a[i]]
        for j in range(n):
            if j!=i:
                q=a[j][i]
                a[j]=[bounded(x-q*y) for x,y in zip(a[j],a[i])]
    inv=[row[n:] for row in a]
    for i in range(n):
        for j in range(n):
            if sum(s[i][k]*inv[k][j] for k in range(n))!=F(i==j):
                raise ValueError("inverse residual mismatch")
    return inv


def automatic_slack(d, lo, hi, selected, weights=None, steps=12):
    """Return (certified, mu_lower, mu_upper) for one fixed interval majorant.

    mu_lower>0 is a guaranteed non-strict D-metric margin on a
    positive subspace. mu_upper brackets the spectral margin of
    this majorant, NOT the best possible actual PDE/certificate margin.
    """
    if type(steps) is not int or not 0<=steps<=24:
        raise ValueError("invalid refinement step count")
    g,s=signed_margin_matrix(d,lo,hi,selected,F(1),weights)
    if g is None:
        return True,F(1),F(1)
    if s is None or not positive_ldl(s)[0]:
        return False,None,None
    inv=inverse_spd(s)
    norm=max(sum(abs(x) for x in row) for row in inv)
    lower=bounded(1/(g*norm))
    upper=F(1)
    if not 0<lower<=upper:
        raise ValueError("unexpected slack range")
    q=len(s)
    for _ in range(steps):
        if lower==upper:
            break
        mid=bounded((lower+upper)/2)
        shifted=[[s[i][j]-(mid*g if i==j else F(0))
                  for j in range(q)] for i in range(q)]
        if positive_ldl(shifted)[0]:
            lower=mid
        else:
            upper=mid
    return True,lower,upper


def automatic_terminal(d,lo,hi,selected,L,gauge=(),weights=None,steps=12):
    """Compose automatic slack with the conditional state-terminal metric."""
    selected,gauge=tuple(selected),tuple(gauge)
    unit=terminal_metric(d,L,gauge,F(1))
    if not unit:
        return True,F(1),F(1),[]
    if len(d)-len(selected)!=len(unit):
        return False,None,None,None
    ok,lower,upper=automatic_slack(d,lo,hi,selected,weights,steps)
    if not ok:
        return False,None,None,None
    return True,lower,upper,[[bounded(lower*x) for x in row] for row in unit]


class Tests(unittest.TestCase):
    def test_signed_example_and_bracket(self):
        y=point_case()
        self.assertEqual(automatic_slack([1]*4,y,y,[0],steps=0),
                         (True,F(1,5),F(1)))
        ok,l,h=automatic_slack([1]*4,y,y,[0],steps=12)
        self.assertTrue(ok)
        self.assertLessEqual(l,F(1,4))
        self.assertGreaterEqual(h,F(1,4))
        self.assertLessEqual(h-l,F(1,4096))
        self.assertGreater(l,F(249,1000))

    def test_exact_diagonal_slack(self):
        y=[[1,0,0],[0,F(4,5),0],[0,0,F(4,5)]]
        ok,l,h=automatic_slack([1]*3,y,y,[0])
        self.assertTrue(ok)
        self.assertEqual(l,F(9,25))
        self.assertGreaterEqual(h,l)

    def test_tiny_positive_slack(self):
        e=F(1,1<<40)
        y=[[1,0],[0,1-e]]
        ok,l,h=automatic_slack([1,1],y,y,[0],steps=0)
        self.assertTrue(ok)
        self.assertEqual(l,2*e-e*e)
        self.assertLess(l,F(1,1<<24))

    def test_reject_boundary_and_rank(self):
        y=[[1,0],[0,1]]
        self.assertEqual(automatic_slack([1,1],y,y,[0]),(False,None,None))
        y=[[10],[10]]
        self.assertEqual(automatic_slack([1,1],y,y,[0]),(True,F(1),F(1)))

    def test_compatible_terminal_composition(self):
        y=[[F(1,2),F(4,5),0],[F(1,3),0,F(4,5)],[1,0,0]]
        L=[[F(1,2)],[F(1,3)]]
        ok,l,h,C=automatic_terminal([1]*3,y,y,[0],L,steps=12)
        self.assertTrue(ok)
        self.assertLessEqual(l,F(9,25))
        self.assertGreaterEqual(h,F(9,25))
        self.assertGreater(l,F(359,1000))
        self.assertEqual(C,terminal_metric([1]*3,L,[],l))
        self.assertEqual(automatic_terminal([1]*3,y,y,[],L),
                         (False,None,None,None))

    def test_invalid_steps(self):
        for bad in (True,-1,25,1.0):
            with self.assertRaises(ValueError):
                automatic_slack([1],[[0]],[[0]],[],steps=bad)

    def test_independent_interval_psd_checks(self):
        rng=Random(21161205)
        d=[F(1),F(2),F(3),F(4)]
        accepted=0
        for _ in range(32):
            lo=[[F(i==0) if j==0 else F(rng.randrange(-4,5),8)
                 for j in range(4)] for i in range(4)]
            hi=[row[:] for row in lo]
            hi[1][1]+=F(1,20)
            hi[2][2]+=F(1,20)
            ok,mu,upper=automatic_slack(d,lo,hi,[0],[1,2,3],steps=6)
            if not ok:
                continue
            accepted+=1
            self.assertGreater(mu,0)
            self.assertLessEqual(upper-mu,F(1,64))
            for a,b in product((lo[1][1],hi[1][1]),(lo[2][2],hi[2][2])):
                y=[row[:] for row in lo]
                y[1][1],y[2][2]=a,b
                def dot(i,j):
                    return sum(y[k][i]*y[k][j]/d[k] for k in range(4))
                g=dot(0,0)
                s=[[(1-mu)*g*F(i==j) -
                    (g*dot(i+1,j+1)-dot(0,i+1)*dot(0,j+1))
                    for j in range(3)] for i in range(3)]
                for k in range(1,4):
                    for I in combinations(range(3),k):
                        self.assertGreaterEqual(determinant_direct([[s[i][j] for j in I]
                                                                    for i in I]),0)
        self.assertGreaterEqual(accepted,16)
        print("accepted interval boxes:",accepted,"exact PSD vertices:",4*accepted)


if __name__=="__main__":
    unittest.main()
