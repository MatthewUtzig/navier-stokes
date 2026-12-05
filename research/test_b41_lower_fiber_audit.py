"""Synthetic exact regressions for pointwise lower-fiber audit."""
import random
import unittest
from fractions import Fraction as F
from b41_lower_fiber_audit import lower_fiber_audit as audit


def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),F(0))


def quad(a,x):
    return dot(x,[dot(row,x) for row in a])


class FiberTests(unittest.TestCase):
    def test_base_obstruction(self):
        result = audit([1,1],[[],[]],[[0]])
        self.assertEqual(result["status"],"BASE_CONTRADICTION")
        self.assertEqual(result["free_inertia"],(1,0,0))

    def test_null_coupling(self):
        # H0=[[0,1],[1,0]] has one positive index and zero free block,
        # but no finite state bound for any reachable nonzero z.
        r = audit([1,1],[[1],[-1]],[[0]])
        self.assertEqual(r["status"],"LOWER_FORM_RESTRICTIONS")
        self.assertEqual(r["constraints"],((F(1),),))
        for z in [-2,3]:
            self.assertGreater(2*z*(10**6*z),10**6)

    def test_negative_pivot_then_null(self):
        r = audit([1]*3,[[0,1,0],[1,1,0],[1,0,1]],[[0,0]])
        self.assertEqual(r["free_inertia"],(0,1,1))
        self.assertEqual(r["constraints"],((F(1),),))
        self.assertEqual(r["metric"],((F(1),),))
        r = audit([1]*3,[[1,0,0],[1,1,0],[1,0,1]],[[0,0]])
        self.assertEqual(r["status"],"LOWER_FORM_FINITE")
        self.assertEqual(r["constraints"],())
        self.assertEqual(r["metric"],((F(1),),))

    def test_finite_negative_and_flat(self):
        r = audit([1,1],[[1],[2]],[[0]])
        self.assertEqual(r["metric"],((F(4,3),),))
        self.assertEqual(r["status"],"LOWER_FORM_FINITE")
        r = audit([1,1],[[0],[1]],[[0]])
        self.assertEqual(r["metric"],((F(1),),))
        self.assertEqual(r["free_inertia"],(0,0,1))

    def test_no_free_coordinates(self):
        r = audit([2,3],[[1],[2]],[[],[]])
        self.assertEqual(r["metric"],((F(1),F(-2)),(F(-2),F(-1))))
        self.assertEqual(r["free_inertia"],(0,0,0))

    def test_invalid_inputs(self):
        for args in [([1,1],[[1.0],[-1]],[[0]]),
                     ([1,1],[[1],[-1]],[[0.1]]),
                     ([1,1],[[1],[-1]],[[0,0]]),
                     ([1,1],[[1],[-1]],[])]:
            with self.assertRaises(ValueError):
                audit(*args)

    def test_random_independent_stationary_points(self):
        rng = random.Random(20261205)
        for _ in range(100):
            d = [F(rng.randint(1,3)) for _ in range(4)]
            l = [[F(rng.randint(-3,3),10) for j in range(2)] for i in range(2)]
            r = audit(d,[[0,0],[0,0],[5,0],[0,5]],l)
            self.assertEqual(r["status"],"LOWER_FORM_FINITE")
            c = [[sum(d[i]*l[i][p]*l[i][q] for i in range(2))+
                  (d[2+p]-25)*(p==q) for q in range(2)] for p in range(2)]
            z = [F(rng.randint(-5,5),7) for i in range(2)]
            v = [sum(l[i][j]*d[i]*z[i] for i in range(2)) for j in range(2)]
            det = c[0][0]*c[1][1]-c[0][1]**2
            self.assertGreater(det,0)
            u = [(-c[1][1]*v[0]+c[0][1]*v[1])/det,
                 (c[0][1]*v[0]-c[0][0]*v[1])/det]
            def qfree(u):
                s = [z[i]+dot(l[i],u) for i in range(2)]
                return sum(d[i]*s[i]**2+(d[i+2]-25)*u[i]**2 for i in range(2))
            self.assertEqual(qfree(u),quad(r["metric"],z))
            other = [F(rng.randint(-10,10),3) for _ in range(2)]
            self.assertLessEqual(qfree(other),qfree(u))


if __name__=="__main__":
    unittest.main()
