"""Conditional uniform terminal metric from a possibly varying B.41 subspace."""
from fractions import Fraction as F
from random import Random
import unittest

from check_b41_exterior_moment import rat
from check_b41_selected_column_signed_ldl import certify_signed, positive_ldl, bounded


def terminal_metric(d, L, gauge, mu):
    """Return exact C=mu*(J D^-1 J^T)^-1 for the retained slaved rows.

    Assumes exact gauge independence, the state inequality/base state,
    and a positive subspace of the required dimension with H>=mu*D
    on that subspace; this function does not establish those hypotheses.
    """
    n, a = len(d), len(L)
    if not 1 <= n <= 24 or a > n:
        raise ValueError("invalid state dimensions")
    b = n-a
    if any(len(row) != b for row in L):
        raise ValueError("invalid free graph")
    d = [rat(x) for x in d]
    L = [[rat(x) for x in row] for row in L]
    mu = rat(mu)
    if min(d) <= 0 or mu <= 0:
        raise ValueError("nonpositive metric or margin")
    gauge = tuple(gauge)
    if (any(type(i) is not int or not 0 <= i < a for i in gauge)
            or len(set(gauge)) != len(gauge)):
        raise ValueError("invalid gauge coordinates")
    keep = [i for i in range(a) if i not in gauge]
    k = len(keep)
    if k == 0:
        return []
    K = [[bounded((1/d[i] if i==j else F(0)) +
                  sum(L[i][l]*L[j][l]/d[a+l] for l in range(b)))
          for j in keep] for i in keep]
    A = [row[:] + [F(i==j) for j in range(k)] for i,row in enumerate(K)]
    for i in range(k):
        p = A[i][i]
        if p <= 0:
            raise ValueError("unexpected nonpositive metric pivot")
        A[i] = [bounded(x/p) for x in A[i]]
        for j in range(k):
            if j == i:
                continue
            q = A[j][i]
            A[j] = [bounded(x-q*y) for x,y in zip(A[j],A[i])]
    C = [[bounded(mu*x) for x in row[k:]] for row in A]
    if any(C[i][j] != C[j][i] for i in range(k) for j in range(k)):
        raise ValueError("asymmetric inverse")
    if not positive_ldl(C)[0]:
        raise ValueError("nonpositive inverse")
    for i in range(k):
        for j in range(k):
            if sum(K[i][l]*C[l][j] for l in range(k)) != mu*F(i==j):
                raise ValueError("inverse residual mismatch")
    return C


def signed_terminal_receipt(d, lo, hi, selected, L, gauge=(), mu=F(1,4),
                            weights=None):
    """Conditional composition, not a verification of actual state hypotheses.

    Returns (certified, metric_matrix); None is inconclusive. The
    zero retained dimension is immediate from exact gauge independence.
    A nonzero dimension requires equality with the selected-column budget.
    """
    mu = rat(mu)
    if not 0 < mu < 1:
        raise ValueError("signed receipt requires 0 < mu < 1")
    selected, gauge = tuple(selected), tuple(gauge)
    C = terminal_metric(d,L,gauge,mu)
    if not C:
        return True, []
    if len(d)-len(selected) != len(C):
        return False, None
    ok, _, _ = certify_signed(d,lo,hi,selected,1-mu,weights)
    return (True,C) if ok else (False,None)


def mv(A,x):
    return [sum(a*b for a,b in zip(row,x)) for row in A]


class Tests(unittest.TestCase):
    def test_scalar_exact(self):
        self.assertEqual(terminal_metric([2,3],[[F(1,2)]],[],F(1,4)),
                         [[F(3,7)]])

    def test_gauge_ignored(self):
        self.assertEqual(terminal_metric([2,99,3],[[F(1,2)],[9]],[1],F(1,4)),
                         [[F(3,7)]])
        self.assertEqual(terminal_metric([2,99,3],[[1],[9]],[0,1],F(1,4)),[])

    def test_no_free_coordinates(self):
        self.assertEqual(terminal_metric([2,3],[[],[]],[],F(1,2)),
                         [[F(1),F(0)],[F(0),F(3,2)]])

    def test_composition(self):
        # The selected anchor v spans the base-state free graph.
        # H=I-vv^T/||v||^2 is compatible with H>=I-YY^T.
        y = [[F(1,2),F(4,5),0],[F(1,3),0,F(4,5)],[1,0,0]]
        L = [[F(1,2)],[F(1,3)]]
        ok,C = signed_terminal_receipt([1]*3,y,y,[0],L,mu=F(1,4))
        self.assertTrue(ok)
        self.assertEqual(C,terminal_metric([1]*3,L,[],F(1,4)))
        self.assertEqual(signed_terminal_receipt([1]*3,y,y,[0],L,mu=F(1,2)),
                         (False,None))
        self.assertEqual(signed_terminal_receipt([1]*3,y,y,[],L),
                         (False,None))

    def test_gauge_composition(self):
        # The anchors span the gauge axis and the retained free graph.
        y = [[0,F(1,2),0],[1,0,0],[0,1,0]]
        L = [[F(1,2)],[9]]
        ok,C = signed_terminal_receipt([1]*3,y,y,[0,1],L,[1],F(1,2))
        self.assertTrue(ok)
        self.assertEqual(C,[[F(2,5)]])

    def test_invalid(self):
        for args in [([0,1],[[1]],[],1),([1,1],[[1]],[True],1),
                     ([1,1],[[1]],[0,0],1),([1,1],[[1,2]],[],1),
                     ([1,1],[[1]],[],0)]:
            with self.assertRaises(ValueError):
                terminal_metric(*args)

    def test_independent_sharp_weighted_minimum(self):
        rng = Random(21051205)
        for _ in range(128):
            d = [F(rng.randrange(1,10),rng.randrange(1,6)) for i in range(5)]
            L = [[F(rng.randrange(-4,5),5) for j in range(2)]
                 for i in range(3)]
            z = [F(rng.randrange(-5,6),7) for i in range(2)]
            C = terminal_metric(d,L,[1],F(1,3))
            # J retains slaved coordinates 0 and 2, and subtracts L' u.
            J = [[F(i==j) for j in range(3)]+[-v for v in L[i]]
                 for i in (0,2)]
            y = [3*v for v in mv(C,z)]
            xstar = [sum(J[i][j]*y[i] for i in range(2))/d[j]
                     for j in range(5)]
            self.assertEqual(mv(J,xstar),z)
            minimum = sum(a*b for a,b in zip(z,y))
            self.assertEqual(sum(a*x*x for a,x in zip(d,xstar)),minimum)
            u = [F(rng.randrange(-4,5),3) for i in range(2)]
            lu = mv(L,u)
            x = [z[0]+lu[0],F(rng.randrange(-4,5),3),z[1]+lu[2]]+u
            self.assertEqual(mv(J,x),z)
            self.assertGreaterEqual(sum(a*v*v for a,v in zip(d,x)),minimum)


if __name__ == "__main__":
    unittest.main()
