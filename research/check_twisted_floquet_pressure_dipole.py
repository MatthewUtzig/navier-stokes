#!/usr/bin/env python3
"""Exact-rational checks for the twisted Floquet pressure-dipole lemma.

This checker validates the complex-homogeneity factorization, the exact
symmetric-tensor example, the rational Floquet frequency gaps, and the
uniform scalar inequality used in the modewise estimate.  It does not
verify the analytic annular integration by parts, a candidate profile's
far-field expansion, or the external numerical certificate.
"""
from dataclasses import dataclass
from fractions import Fraction as F


@dataclass(frozen=True)
class QComplex:
    """Gaussian rational a + i b, with a,b in Fraction."""
    re: F
    im: F = F(0)

    def __add__(self, other):
        if not isinstance(other, QComplex):
            other = QComplex(F(other), F(0))
        return QComplex(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self):
        return QComplex(-self.re, -self.im)

    def __sub__(self, other):
        if not isinstance(other, QComplex):
            other = QComplex(F(other), F(0))
        return self + (-other)

    def __rsub__(self, other):
        return QComplex(F(other), F(0)) - self

    def __mul__(self, other):
        if not isinstance(other, QComplex):
            other = QComplex(F(other), F(0))
        return QComplex(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    __rmul__ = __mul__

    def conjugate(self):
        return QComplex(self.re, -self.im)

    def norm_squared(self):
        return self.re * self.re + self.im * self.im

    def __truediv__(self, other):
        if not isinstance(other, QComplex):
            other = QComplex(F(other), F(0))
        assert other.norm_squared() != 0
        return self * other.conjugate() * (1 / other.norm_squared())

    def __rtruediv__(self, other):
        return QComplex(F(other), F(0)) / self


def check_complex_homogeneity(kappa: F) -> None:
    """Check the l=1 Laplacian/source factors for beta=-2+i*kappa."""
    beta = QComplex(F(-2), kappa)
    beta_plus_two = beta + 2
    laplace_eigenvalue = beta * (beta + 1) - 2

    # Exact factorization of the spherical l=1 Laplacian eigenvalue.
    assert laplace_eigenvalue == beta_plus_two * (beta - 1)

    if kappa == 0:
        # The source l=1 moment and the pressure multiplier both vanish.
        # The r^-2 degree-one pressure is harmonic and must not be inverted.
        assert beta_plus_two == QComplex(F(0), F(0))
        assert laplace_eigenvalue == QComplex(F(0), F(0))
        return

    minus_laplacian = -laplace_eigenvalue
    assert minus_laplacian == beta_plus_two * (1 - beta)

    # The annular double-divergence identity supplies beta+2 in the source.
    # Cancelling it leaves the bounded factor 1/(1-beta), not 1/(i*kappa).
    assert beta_plus_two / minus_laplacian == 1 / (1 - beta)


def check_symmetric_tensor_example(kappa: F) -> None:
    """Check T_ij=r^beta(theta_i*c_j+theta_j*c_i), c=e_3.

    Its exact angular moments are a=(16*pi/3)c and
    b=(8*pi/3)(beta+1)c.  Thus b-a=(8*pi/3)(beta-1)c and the
    nonresonant pressure coefficient is p=-2c for every kappa != 0.
    """
    beta = QComplex(F(-2), kappa)
    beta_plus_two = beta + 2
    beta_minus_one = beta - 1
    b_minus_a_without_pi = F(8, 3) * beta_minus_one

    # After multiplying the pressure moment by 3/(4*pi), its source
    # coefficient is 2*(beta+2)*(beta-1)c.
    source_coefficient_without_pi = (
        F(2) * beta_plus_two * beta_minus_one
    )
    pressure_multiplier = beta_plus_two * (1 - beta)

    if kappa == 0:
        assert source_coefficient_without_pi == QComplex(F(0), F(0))
        assert pressure_multiplier == QComplex(F(0), F(0))
        return

    pressure_coefficient = QComplex(F(-2), F(0))
    assert pressure_multiplier * pressure_coefficient == source_coefficient_without_pi
    assert (
        F(3, 4) * b_minus_a_without_pi / (1 - beta)
        == pressure_coefficient
    )


def check_floquet_gap(p: int, q: int) -> None:
    """Check normalized frequencies n-m*p/q for m=-1,0,1."""
    assert q > 0 and 0 <= p * 2 <= q
    frequencies = {
        (m, n): F(n) - F(m * p, q)
        for m in (-1, 0, 1)
        for n in range(-2, 3)
    }
    zero_modes = {mode for mode, value in frequencies.items() if value == 0}
    if p == 0:
        assert zero_modes == {(-1, 0), (0, 0), (1, 0)}
        nonzero = [abs(v) for v in frequencies.values() if v]
        assert min(nonzero) == F(1)
    else:
        assert zero_modes == {(0, 0)}
        nonzero = [abs(v) for v in frequencies.values() if v]
        assert min(nonzero) == F(p, q)


def check_uniform_inequality(x: F) -> None:
    """Verify (3+x)^2 <= 2(9+x^2) exactly for x >= 0."""
    assert x >= 0
    assert 2 * (9 + x * x) - (3 + x) ** 2 == (x - 3) ** 2
    assert (3 + x) ** 2 <= 2 * (9 + x * x)


def main() -> None:
    kappas = [F(0), F(1, 38), F(1, 19), F(1, 7), F(1, 3), F(1), F(3), F(10)]
    for kappa in kappas:
        check_complex_homogeneity(kappa)
        check_symmetric_tensor_example(kappa)

    # alpha = 2*pi*p/q; the actual frequencies are (2*pi/L)*(n-m*p/q).
    # The q=19 and q=38 cases cover common 19-fold and half-step twists.
    for p, q in ((0, 1), (1, 19), (1, 38), (1, 2), (2, 7)):
        check_floquet_gap(p, q)

    for x in (F(0), F(1, 38), F(1, 19), F(1), F(3), F(10), F(100)):
        check_uniform_inequality(x)

    print("PASS: exact complex-homogeneity and pressure-factor cancellation")
    print("PASS: symmetric tensor has p=-2c for every nonzero Floquet frequency")
    print("PASS: rotational Floquet gaps and resonant-mode classification")
    print("PASS: uniform modewise bound has no small-twist 1/|kappa| loss")


if __name__ == "__main__":
    main()
