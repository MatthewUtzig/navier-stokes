import unittest
from fractions import Fraction as F

from actuator_compact_shape_audit import (
    add, derivative, exact_norms, integral, mul, orbit, power,
)


class ActuatorShapeTests(unittest.TestCase):
    def test_polynomial_calculus(self):
        p = power({0:1,1:-1},3)
        self.assertEqual(p,{0:1,1:-3,2:3,3:-1})
        self.assertEqual(derivative(p),{0:-3,1:6,2:-3})
        self.assertEqual(integral(p,F(0),F(1)),F(1,4))

    def test_screw_and_flip_orbit(self):
        for m in (1,2,19):
            for i in range(-4,5):
                for j in range(-4,5):
                    k,ell,labels=orbit(m,i,j)
                    self.assertEqual((k+ell//m)%2,0)
                    self.assertEqual({(2*q-p,m*p) for p,q in labels},
                                     {(k,ell),(k,-ell)})
                    for p,q in labels:
                        self.assertEqual(max(abs(q),abs(q-p)),
                                         max(abs(j),abs(j-i)))

    def test_all_zero_and_nonzero_mode_cases(self):
        for i,j in ((0,0),(0,1),(2,1),(1,1),(-1,2)):
            d=exact_norms(19,i,j,F(1),F(2),F(1))
            self.assertGreater(d["energy_over_pi"],0)
            self.assertGreater(d["gradient_energy_over_pi"],0)
            self.assertEqual(d["gradient_energy_over_pi"],d["curl_energy_over_pi"])
            self.assertEqual(d["support_radius_squared"],3)

    def test_temporal_factor(self):
        zero=exact_norms(19,0,0,1,2,1)
        nonzero=exact_norms(19,0,1,1,2,1)
        for key in ("energy_over_pi","gradient_energy_over_pi"):
            self.assertEqual(zero[key],2*nonzero[key])

    def test_reflection_and_negation_norms(self):
        a=exact_norms(19,2,3,1,2,F(2,3))
        for i,j in ((-2,1),(-2,-3),(2,-1)):
            b=exact_norms(19,i,j,1,2,F(2,3))
            for key in ("energy_over_pi","gradient_energy_over_pi"):
                self.assertEqual(a[key],b[key])

    def test_axisymmetric_energy_independent_exact_expansion(self):
        # Independently expand s( A+s A')^2 for A=(s-1)^3(2-s)^3
        # using direct integer convolution and rational integration.
        def conv(x,y):
            z=[0]*(len(x)+len(y)-1)
            for i,a in enumerate(x):
                for j,b in enumerate(y):
                    z[i+j]+=a*b
            return z
        base=[-2,3,-1]
        a=conv(conv(base,base),base)
        t=[(n+1)*x for n,x in enumerate(a)]
        rad=sum(F(v*(2**(n+2)-1),n+2) for n,v in enumerate(conv(t,t)))
        z=[0,1,0,-3,0,3,0,-1]
        axial=sum(F(2*v,n+1) for n,v in enumerate(conv(z,z)) if n%2==0)
        self.assertEqual(exact_norms(19,0,0,1,2,1)["energy_over_pi"],4*rad*axial)

    def test_gradient_curl_identity_rational_supports(self):
        for i,j in ((0,0),(1,0),(2,1),(-3,2)):
            for a,b,c in ((F(1,3),F(7,4),F(2,5)),(2,4,F(3,2))):
                d=exact_norms(19,i,j,a,b,c)
                self.assertEqual(d["gradient_energy_over_pi"],d["curl_energy_over_pi"])

    def test_invalid_bounds_and_floats(self):
        for args in ((19,0,0,0,2,1),(19,0,0,2,1,1),
                     (19,0,0,1,2,0),(19,0,0,1.0,2,1),(0,0,0,1,2,1)):
            with self.assertRaises(ValueError):
                exact_norms(*args)


if __name__=="__main__":
    unittest.main()
