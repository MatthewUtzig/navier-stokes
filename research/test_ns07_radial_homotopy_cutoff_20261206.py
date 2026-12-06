"""Regression checks for the explicit radial-homotopy DSS cutoff.

These tests validate scalar formulas and a polynomial curl identity. They are
not a proof of profile existence, nonlinear stability, or Navier-Stokes blowup.
"""
import math
import unittest


def i1(r):
    if r < 1e-3:
        return sum((-1.0)**n * r**n / (n+2) for n in range(12))
    return (r - math.log1p(r)) / (r*r)


def i2(r):
    if r < 1e-3:
        return sum((-1.0)**n * (n+1) * r**n / (n+3) for n in range(12))
    return (1+r - 2*math.log1p(r) - 1/(1+r)) / (r**3)


def simpson(f, a, b, n=4000):
    h = (b-a)/n
    total = f(a) + f(b)
    total += 4*sum(f(a+k*h) for k in range(1, n, 2))
    total += 2*sum(f(a+k*h) for k in range(2, n, 2))
    return total*h/3


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def linear_field(y):
    return (y[0], -y[1], 0.0)  # divergence-free, homogeneous of degree one


def potential_for_linear_field(y):
    # For W(ty)=tW(y), the homotopy integral is (W(y) x y)/3.
    return tuple(v/3 for v in cross(linear_field(y), y))


class RadialHomotopyCutoffTests(unittest.TestCase):
    def test_closed_forms_against_quadrature(self):
        for r in (0.01, 0.1, 1.0, 10.0):
            q1 = simpson(lambda t: t/(1+r*t), 0.0, 1.0)
            q2 = simpson(lambda t: t*t/(1+r*t)**2, 0.0, 1.0)
            self.assertAlmostEqual(i1(r), q1, delta=2e-10)
            self.assertAlmostEqual(i2(r), q2, delta=2e-10)

    def test_scalar_inequalities_over_log_grid(self):
        radii = (0.0, 1e-12, 1e-8, 1e-4, 0.01, 0.1, 0.5,
                 1.0, 2.0, 10.0, 1e2, 1e4, 1e8)
        for r in radii:
            self.assertGreaterEqual(i1(r), 0.0)
            self.assertGreaterEqual(i2(r), 0.0)
            self.assertLessEqual(i1(r), 1/(1+r) + 2e-12)
            self.assertLessEqual(r*i2(r), 1/(1+r) + 2e-12)
            self.assertLessEqual(r*i1(r), 1 + 2e-12)

    def test_small_radius_limits(self):
        self.assertAlmostEqual(i1(0.0), 0.5)
        self.assertAlmostEqual(i2(0.0), 1/3)
        self.assertAlmostEqual(i1(1e-12), 0.5, places=11)
        self.assertAlmostEqual(i2(1e-12), 1/3, places=11)

    def test_homotopy_curl_for_linear_divergence_free_field(self):
        y = (0.4, -0.7, 1.2)
        h = 1e-5
        basis = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
        deriv = [[0.0]*3 for _ in range(3)]
        for j, e in enumerate(basis):
            yp = tuple(y[k] + h*e[k] for k in range(3))
            ym = tuple(y[k] - h*e[k] for k in range(3))
            ap, am = potential_for_linear_field(yp), potential_for_linear_field(ym)
            for i in range(3):
                deriv[i][j] = (ap[i]-am[i])/(2*h)
        curl_a = (deriv[2][1]-deriv[1][2],
                  deriv[0][2]-deriv[2][0],
                  deriv[1][0]-deriv[0][1])
        for got, expected in zip(curl_a, linear_field(y)):
            self.assertAlmostEqual(got, expected, delta=2e-10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
