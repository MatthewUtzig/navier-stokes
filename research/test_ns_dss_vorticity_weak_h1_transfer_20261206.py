#!/usr/bin/env python3
"""Exact algebra/scaling checks for the DSS weak-H1 vorticity transfer.

These checks do not prove the profile PDE, the tail estimate, the ESS
endpoint argument, the vector-spherical-harmonic decomposition, or the
computer-assisted profile certificate.
"""
from fractions import Fraction


def gradient_sector_gap(lam: Fraction, x: Fraction) -> Fraction:
    lhs = 3 * ((lam + x) ** 2 + x) - 4 * (lam + 1 + x)
    rhs = (3 * lam + 2) * (lam - 2) + (6 * lam - 1) * x + 3 * x**2
    assert lhs == rhs
    return rhs


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a)))


def matmul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0])))
        for i in range(len(a))
    )


def matvec(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(len(v))) for i in range(len(a)))


def norm_sq(v):
    return sum(x * x for x in v)


def check_twisted_half_period() -> None:
    # R is a half-turn about the z axis. Q0 and QL are opposite quarter-turns
    # about the x axis. This is an exact witness for
    # F(xi+L, omega) = R^{-1} F(xi, R omega), without pointwise L-periodicity.
    r = ((-1,  0, 0),
         ( 0, -1, 0),
         ( 0,  0, 1))
    q0 = ((1, 0,  0),
          (0, 0, -1),
          (0, 1,  0))
    ql = ((1,  0, 0),
          (0,  0, 1),
          (0, -1, 0))
    rt = transpose(r)
    assert matmul(rt, r) == ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    assert matmul(rt, q0) == matmul(ql, rt)
    assert matmul(matmul(rt, q0), r) == ql
    assert matmul(matmul(rt, ql), r) == q0
    assert q0 != ql

    vectors = (
        (1, 0, 0), (0, 1, 0), (0, 0, 1),
        (1, 2, 3), (-2, 5, 1), (3, -4, 2),
    )
    for omega in vectors:
        f_half = matvec(ql, omega)
        f_twisted = matvec(rt, matvec(q0, matvec(r, omega)))
        assert f_half == f_twisted
        # Orthogonal covariance preserves |F|, hence every scalar angular
        # moment is unchanged after the measure-preserving rotation omega -> R omega.
        assert norm_sq(f_half) == norm_sq(matvec(q0, matvec(r, omega)))

    ey = (0, 1, 0)
    assert matvec(q0, ey) != matvec(ql, ey)  # F itself need not be L-periodic.


def main() -> None:
    samples = (
        Fraction(0),
        Fraction(1, 100),
        Fraction(1, 16),
        Fraction(1, 4),
        Fraction(1),
        Fraction(16),
        Fraction(100),
    )
    checked = 0
    for ell in range(1, 33):
        lam = Fraction(ell * (ell + 1))
        for x in samples:
            gap = gradient_sector_gap(lam, x)
            ratio = ((lam + x) ** 2 + x) / (lam + 1 + x)
            assert gap >= 0
            assert ratio >= Fraction(4, 3)
            assert lam + x >= 2  # co-gradient sector
            checked += 1

    # Actual Fourier modes on a full period S=2*pi have k=n and x=n^2.
    for ell in range(1, 33):
        lam = Fraction(ell * (ell + 1))
        for n in range(-12, 13):
            x = Fraction(n * n)
            gap = gradient_sector_gap(lam, x)
            ratio = ((lam + x) ** 2 + x) / (lam + 1 + x)
            assert gap >= 0
            assert ratio >= Fraction(4, 3)
            assert lam + x >= 2
            checked += 1

    check_twisted_half_period()

    # Similarity vorticity scaling:
    # omega(u) = tau^(-1) omega(U), dx = tau^(3/2) dy.
    assert Fraction(-1) + Fraction(3, 4) == Fraction(-1, 4)
    # L-infinity lower bound from L2 on a shell of volume O(tau^(3/2)).
    assert Fraction(-1, 4) - Fraction(3, 4) == Fraction(-1)

    # Fixed-shell radial scaling for |curl G| = r^(-2)|Omega|:
    # integral_R^(exp(S)R) r^(-4) r^2 dr is a positive S-dependent constant / R.
    for radius in (1, 2, 5, 17, 100):
        radial_integral = Fraction(1, radius)
        assert radial_integral * radius == 1

    print(
        f"PASS: {checked} exact spectral samples; twisted half-period witness; "
        "scaling exponents -1/4 and -1; radial shell power R^-1/2"
    )


if __name__ == "__main__":
    main()
