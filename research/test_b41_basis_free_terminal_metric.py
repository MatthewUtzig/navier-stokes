"""Exact regressions for basis-free weighted terminal quotient metric."""
from fractions import Fraction as F
from random import Random
import unittest
from b41_basis_free_terminal_metric import terminal_certificate
from test_b41_descartes_index import point


def mv(A,x):
    return [sum((a*b for a,b in zip(row,x)),F(0)) for row in A]


def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),F(0))


class TerminalTests(unittest.TestCase):
    def test_scalar(self):
        r=terminal_certificate([2,3],point([[0],[3]]),"1/2",[["1/2"]])
        self.assertTrue(r["pass_certificate"])
        self.assertEqual(r["bad_index_upper"],1)
        self.assertEqual(r["quotient_metric"],[[F(12,7)]])
        self.assertEqual(r["Q_lower_metric"],[[F(6,7)]])
        self.assertTrue(r["strict_if_nonzero_retained_state"])
        self.assertFalse(r["upstream_mapping_verified"])

    def test_gauge(self):
        r=terminal_certificate([2,100,3],point([[0],[400],[3]]),
                               "1/2",[["1/2"],[9]],gauge=[1])
        self.assertTrue(r["pass_certificate"])
        self.assertEqual(r["retained_slaved_indices"],[0])
        self.assertEqual(r["Q_lower_metric"],[[F(6,7)]])
        self.assertTrue(r["state_and_gauge_independence_assumed"])

    def test_all_gauge(self):
        r=terminal_certificate([1,1],point([[3],[3]]),1,[[1]],gauge=[0])
        self.assertTrue(r["pass_certificate"])
        self.assertEqual(r["Q_lower_metric"],[])
        self.assertIsNone(r["bad_index_upper"])

    def test_tau_one(self):
        r=terminal_certificate([1,1],point([[0],[2]]),1,[[0]])
        self.assertTrue(r["pass_certificate"])
        self.assertEqual(r["Q_lower_metric"],[[F(0)]])
        self.assertTrue(r["strict_if_nonzero_retained_state"])

    def test_inconclusive(self):
        r=terminal_certificate([1,1],point([[3,0],[0,3]]),1,[[0]])
        self.assertFalse(r["pass_certificate"])
        self.assertIsNone(r["Q_lower_metric"])
        self.assertFalse(r["strict_if_nonzero_retained_state"])

    def test_weighted_minimum_identity(self):
        rng=Random(551)
        for _ in range(100):
            a,b=rng.randint(1,4),rng.randint(0,3)
            d=[F(rng.randint(1,5),rng.randint(1,5)) for i in range(a+b)]
            L=[[F(rng.randint(-4,4),3) for j in range(b)] for i in range(a)]
            gauges=[i for i in range(a) if rng.randrange(3)==0]
            A=[i for i in range(a) if i not in gauges]
            if not A:
                continue
            r=terminal_certificate(d,[[] for _ in d],"1/3",L,gauges)
            self.assertTrue(r["pass_certificate"])
            M=r["quotient_metric"]
            z=[F(rng.randint(-5,5),2) for _ in A]
            w=[F(rng.randint(-5,5),2) for _ in range(b)]
            R=A+list(range(a,a+b))
            D=[d[i] for i in R]
            k=len(A)
            J=[[F(i==j) for j in range(k)]+[-v for v in L[h]]
               for i,h in enumerate(A)]
            Mz=mv(M,z)
            xstar=[sum((J[i][j]*Mz[i] for i in range(k)),F(0))/D[j]
                   for j in range(k+b)]
            self.assertEqual(mv(J,xstar),z)
            self.assertEqual(dot(xstar,[u*v for u,v in zip(D,xstar)]),dot(z,Mz))
            x=[z[i]+dot(L[h],w) for i,h in enumerate(A)]+w
            self.assertEqual(mv(J,x),z)
            e=[u-v for u,v in zip(x,xstar)]
            self.assertEqual(dot(x,[u*v for u,v in zip(D,x)]),
                             dot(z,Mz)+dot(e,[u*v for u,v in zip(D,e)]))

    def test_invalid(self):
        for gauge in [[0,0],[True],[1]]:
            with self.assertRaises(ValueError):
                terminal_certificate([1,1],point([[0],[2]]),1,[[0]],gauge)
        with self.assertRaises(ValueError):
            terminal_certificate([1,1],point([[0],[2]]),1,[[]])
        with self.assertRaises(ValueError):
            terminal_certificate([0,1],point([[0],[2]]),1,[[0]],gauge=[0])


if __name__=="__main__":
    unittest.main(verbosity=2)
