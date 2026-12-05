"""Deterministic exact regressions for the B.41 sign-count diagnostic."""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from random import Random
import unittest
from b41_descartes_index import certify, upper_nonnegative_roots


def point(Y):
    return [[(x, x) for x in row] for row in Y]


def gram_shift(d, Y, tau):
    m = len(Y[0])
    return [[(tau if j == k else F(0)) -
             sum((Y[i][j]*Y[i][k]/d[i] for i in range(len(d))), F(0))
             for k in range(m)] for j in range(m)]


def inertia(A):
    """Independent exact congruence count, including zero pivots."""
    n = len(A)
    if not n:
        return (0, 0, 0)
    for i in range(n):
        a = A[i][i]
        if a:
            J = [j for j in range(n) if j != i]
            p, q, z = inertia([[A[j][k]-A[j][i]*A[i][k]/a
                                for k in J] for j in J])
            return p+int(a>0), q+int(a<0), z
    for i in range(n):
        for j in range(i+1, n):
            a = A[i][j]
            if a:
                J = [k for k in range(n) if k not in (i,j)]
                p,q,z = inertia([[A[k][l] -
                     (A[k][i]*A[j][l]+A[k][j]*A[i][l])/a
                     for l in J] for k in J])
                return p+1,q+1,z
    return 0,0,n


def det(A):
    n = len(A)
    val = F(0)
    for p in permutations(range(n)):
        term = F((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
        for i,j in enumerate(p):
            term *= A[i][j]
        val += term
    return val


def coefficients(A):
    n = len(A)
    return [sum((det([[A[i][j] for j in I] for i in I])
                 for I in combinations(range(n), k)), F(0))
            for k in range(n+1)]


class CertificateTests(unittest.TestCase):
    def test_moment_separation(self):
        r = certify([1,1], [[(3,3),(0,0)],[(0,0),("3/4","4/5")]], 1, "9/10")
        self.assertTrue(r["pass"])
        self.assertEqual(r["bad_index_upper"], 1)

    def test_threshold_equality(self):
        for b in [0,1]:
            r = certify([1,1], point([[1,0],[0,0]]), b, 1)
            self.assertEqual(r["bad_index_upper"],1)
            self.assertEqual(r["pass"], b==1)
        r = certify([1,1], point([[1,0],[0,1]]), 1, 1)
        self.assertFalse(r["pass"])
        self.assertEqual(r["bad_index_upper"],2)

    def test_empty_and_rectangular(self):
        self.assertTrue(certify([2,3], [[],[]], 0, 1)["pass"])
        r=certify([1],point([[0,0,1]]),0,1)
        self.assertEqual(r["bad_index_upper"],1)
        self.assertFalse(r["pass"])

    def test_sign_dp_exhaustive(self):
        ranges = [(-1,-1),(0,0),(1,1),(-1,0),(0,1),(-1,1)]
        for tail in product(ranges, repeat=4):
            best=0
            for s in product(*[[x for x in (-1,0,1) if l<=x<=h] for l,h in tail]):
                raw=(1,)+s
                nz=[x for x in raw if x]
                trailing=len(raw)-1-max(i for i,x in enumerate(raw) if x)
                best=max(best,trailing+sum(x!=y for x,y in zip(nz,nz[1:])))
            self.assertEqual(upper_nonnegative_roots([(1,1),*tail]),best)

    def test_exact_point_inertia(self):
        rng=Random(4105)
        for _ in range(96):
            n,m=rng.randint(1,4),rng.randint(0,4)
            d=[F(rng.randint(1,4)) for i in range(n)]
            Y=[[F(rng.randint(-4,4),2) for j in range(m)] for i in range(n)]
            tau=F(rng.randint(1,4),4)
            C=gram_shift(d,Y,tau)
            p,q,z=inertia(C)
            r=certify(d,point(Y),0,tau)
            self.assertEqual(r["bad_index_upper"],q+z)
            self.assertEqual(r["coefficient_intervals"],[(x,x) for x in coefficients(C)])

    def test_interval_vertices_and_center(self):
        rng=Random(5105)
        for _ in range(12):
            n,m=2,3
            d=[F(1),F(2)]
            box=[]
            for i in range(n):
                row=[]
                for j in range(m):
                    a=F(rng.randint(-4,4),3)
                    row.append((a,a+F(rng.randint(0,2),5)))
                box.append(row)
            tau=F(3,4)
            r=certify(d,box,1,tau)
            flat=[x for row in box for x in row]
            corners=list(product(*flat))
            corners.append(tuple((a+b)/2 for a,b in flat))
            for v in corners:
                Y=[v[i*m:(i+1)*m] for i in range(n)]
                C=gram_shift(d,Y,tau)
                p,q,z=inertia(C)
                self.assertLessEqual(q+z,r["bad_index_upper"])
                for x,(lo,hi) in zip(coefficients(C),r["coefficient_intervals"]):
                    self.assertTrue(lo<=x<=hi)

    def test_rejections(self):
        for d, box, b, tau in [
            ([0],point([[1]]),0,1), ([1], [[(2,1)]],0,1),
            ([1],point([[1]]),True,1),([1],point([[1]]),0,0),
            ([1],point([[1]]),0,1.0),([1],point([[1]]),0,"1e99999999"),
            ([1],point([[1]*7]),0,1),([1],point([[2**129]]),0,1)]:
            with self.assertRaises(ValueError):
                certify(d,box,b,tau)


if __name__ == "__main__":
    unittest.main(verbosity=2)
