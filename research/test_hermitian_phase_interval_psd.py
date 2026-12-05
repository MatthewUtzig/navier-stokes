from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from random import Random
import unittest
from hermitian_phase_interval_psd import SCHEMA, verify, phase_patterns, complex_form


def data(n,entries,threshold="0",cap=384):
    return dict(schema=SCHEMA,dimension=n,entries=entries,
                threshold=threshold,max_matrices=cap)


def entry(i,j,r0,r1,m0=0,m1=0):
    return [i,j,*map(str,(r0,r1,m0,m1))]


def psd3(a,b,c,z,w,u):
    # Upper entries z=H01,w=H02,u=H12. All principal minors.
    zr,zi=z
    wr,wi=w
    ur,ui=u
    zz=zr*zr+zi*zi
    ww=wr*wr+wi*wi
    uu=ur*ur+ui*ui
    triple=(zr*ur-zi*ui)*wr+(zr*ui+zi*ur)*wi
    return min(a,b,c)>=0 and a*b>=zz and a*c>=ww and b*c>=uu and (
        a*b*c-a*uu-b*ww-c*zz+2*triple>=0)


class HermitianPhaseTests(unittest.TestCase):
    def test_pattern_counts(self):
        for n,count in ((1,1),(2,4),(3,32),(4,384)):
            self.assertEqual(len(list(phase_patterns(n))),count)

    def test_exhaustive_two_by_two(self):
        intervals=list(combinations_with_replacement(range(-1,2),2))
        for a,b,r,m in product(intervals,repeat=4):
            result=verify(data(2,[entry(0,0,*a),entry(0,1,*r,*m),entry(1,1,*b)]))
            expected=a[0]>=0 and b[0]>=0 and a[0]*b[0]>=max(
                x*x+y*y for x,y in product(r,m))
            self.assertEqual(result["status"]=="CERTIFIED",expected)
            if not expected:
                self.assertEqual(result["status"],"BOX_COUNTEREXAMPLE")

    def test_three_by_three_differential_full_vertices(self):
        rng=Random(8751)
        for _ in range(32):
            a,b,c=[rng.randint(0,5) for i in range(3)]
            boxes=[tuple(sorted((rng.randint(-2,2),rng.randint(-2,2))))
                   for i in range(6)]
            t=[entry(0,0,a,a),entry(1,1,b,b),entry(2,2,c,c)]
            t += [entry(i,j,*boxes[2*k],*boxes[2*k+1])
                  for k,(i,j) in enumerate(((0,1),(0,2),(1,2)))]
            expected=all(psd3(a,b,c,v[:2],v[2:4],v[4:6])
                         for v in product(*boxes))
            self.assertEqual(verify(data(3,t))["status"]=="CERTIFIED",expected)

    def test_imaginary_indefinite_witness(self):
        t=[entry(0,0,1,1),entry(0,1,0,0,0,2),entry(1,1,1,1)]
        r=verify(data(2,t))
        self.assertEqual(r["status"],"BOX_COUNTEREXAMPLE")
        a=tuple((F(row[2]),F(row[3])) for row in r["endpoint_entries"])
        v=tuple(F(row[0]) for row in r["vector"])+tuple(F(row[1]) for row in r["vector"])
        self.assertEqual(complex_form(2,a,F(0),v),F(r["shifted_quadratic"]))
        self.assertLess(F(r["shifted_quadratic"]),0)

    def test_singular_and_duplicate_vertices(self):
        # [[1,i],[-i,1]] PSD, singular.
        t=[entry(0,0,1,1),entry(0,1,0,0,1,1),entry(1,1,1,1)]
        r=verify(data(2,t,cap=1))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["distinct_matrices"],1)
        self.assertEqual(r["phase_patterns_enumerated"],4)

    def test_budget_fail_closed(self):
        t=[entry(0,0,3,3),entry(0,1,-1,1,-1,1),entry(1,1,3,3)]
        self.assertEqual(verify(data(2,t,threshold="1",cap=1))["status"],"INCONCLUSIVE")
        self.assertEqual(verify(data(2,t,threshold="1"))["status"],"CERTIFIED")

    def test_missing_duplicate_or_nonreal_diagonal(self):
        good=[entry(0,0,1,1),entry(0,1,0,0),entry(1,1,1,1)]
        for t in (good[:2],good[:2]+[good[0]],
                  [entry(0,0,1,1,0,1),*good[1:]],
                  [entry(0,0,2,1),*good[1:]]):
            with self.assertRaises(ValueError):
                verify(data(2,t))


if __name__=="__main__":
    unittest.main()
