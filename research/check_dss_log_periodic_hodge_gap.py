#!/usr/bin/env python3
"""Exact-rational regression checks for the log-periodic Floquet-Hodge gap."""
from fractions import Fraction as F


def poloidal_kinetic(lam, x):
    return lam * (lam + 1 + x) / (1 + x)


def poloidal_curl(lam, x):
    return lam * ((lam + x) ** 2 + x) / (1 + x)


def toroidal_kinetic(lam, x):
    return F(lam)


def toroidal_curl(lam, x):
    return lam * (lam + x)


def defect(mass, curl):
    return curl - F(4, 3) * mass


def floquet_gap_constant(kappa_lower):
    """Conservative gap from a certified positive lower bound for kappa_Q."""
    kappa = F(kappa_lower)
    if kappa <= 0:
        raise ValueError("kappa lower bound must be positive")
    return min(F(2, 3), kappa * kappa)


def check_mode_family(max_ell=32):
    xs = (F(0), F(1, 4096), F(1, 100), F(1, 4),
          F(1), F(4), F(16), F(100))
    for ell in range(1, max_ell + 1):
        lam = ell * (ell + 1)
        for x in xs:
            lp = poloidal_kinetic(lam, x)
            dp = defect(lp, poloidal_curl(lam, x))
            lt = toroidal_kinetic(lam, x)
            dt = defect(lt, toroidal_curl(lam, x))
            assert dp >= x * lp, (ell, x, "poloidal derivative gap")
            assert dt >= x * lt, (ell, x, "toroidal derivative gap")
            assert dt >= F(2, 3) * lt, (ell, x, "toroidal angular gap")
            if ell >= 2:
                assert dp >= F(80, 21) * lp, (ell, x, "poloidal angular gap")
            elif x > 0:
                assert dp > 0, (ell, x, "nonzero Floquet mode")
    assert defect(poloidal_kinetic(2, F(0)),
                  poloidal_curl(2, F(0))) == 0
    assert defect(toroidal_kinetic(2, F(0)),
                  toroidal_curl(2, F(0))) > 0
    return True


def check_floquet_gap(kappa_lower, max_ell=32):
    kappa = F(kappa_lower)
    c = floquet_gap_constant(kappa)
    xs = (kappa * kappa, 2 * kappa * kappa,
          4 * kappa * kappa, F(1), F(4), F(16))
    for ell in range(1, max_ell + 1):
        lam = ell * (ell + 1)
        for x in xs:
            lp = poloidal_kinetic(lam, x)
            dp = defect(lp, poloidal_curl(lam, x))
            lt = toroidal_kinetic(lam, x)
            dt = defect(lt, toroidal_curl(lam, x))
            assert dp >= c * lp, (ell, x, "poloidal Floquet gap")
            assert dt >= c * lt, (ell, x, "toroidal Floquet gap")
        if ell >= 2:
            lp = poloidal_kinetic(lam, F(0))
            dp = defect(lp, poloidal_curl(lam, F(0)))
            assert dp >= c * lp, (ell, "zero-frequency higher harmonic")
    return c


def main():
    check_mode_family()
    for kappa in (F(1, 100), F(1, 3), F(1), F(3)):
        check_floquet_gap(kappa)
    print("PASS: exact rational Floquet-Hodge mode inequalities")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
