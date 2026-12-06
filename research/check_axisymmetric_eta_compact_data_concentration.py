#!/usr/bin/env python3
"""Exact kinematic/scaling check for concentrated axisymmetric eta data.

The script checks the streamfunction-to-velocity divergence/vorticity
identities with rational polynomial arithmetic and the scaling exponents of a
compactly supported smooth concentration family. It is not a PDE simulation.
"""
from fractions import Fraction as F


def clean(p):
    return {k: v for k, v in p.items() if v != 0}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return clean(out)


def scale(c, a):
    return clean({k: c * v for k, v in a.items()})


def mul(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, ell), y in b.items():
            key = (i + k, j + ell)
            out[key] = out.get(key, F(0)) + x * y
    return clean(out)


def dr(a):
    return clean({(i - 1, j): i * v for (i, j), v in a.items() if i})


def dz(a):
    return clean({(i, j - 1): j * v for (i, j), v in a.items() if j})


def rshift(a, n=1):
    return {(i + n, j): v for (i, j), v in a.items()}


def check_streamfunction(phi):
    phir, phiz = dr(phi), dz(phi)
    ur = scale(F(-1), rshift(phiz))
    uz = add(scale(F(2), phi), rshift(phir))

    # Cylindrical divergence: d_r(r u^r) + r d_z(u^z) = 0.
    divergence_times_r = add(dr(rshift(ur)), rshift(dz(uz)))
    assert not divergence_times_r, divergence_times_r

    # omega^theta = d_z u^r - d_r u^z = -r Delta_5(phi).
    omega = add(dz(ur), scale(F(-1), dr(uz)))
    delta5_times_r = add(
        rshift(add(dr(phir), dz(phiz))),
        scale(F(3), phir),
    )
    assert add(omega, delta5_times_r) == {}, (omega, delta5_times_r)


def main():
    # Even powers of r encode smooth radial dependence in X' in R^4.
    phi = {
        (0, 0): F(1, 3),
        (2, 0): F(-2, 5),
        (0, 1): F(3, 7),
        (0, 2): F(-1, 4),
        (2, 1): F(5, 9),
        (4, 0): F(2, 11),
        (2, 3): F(-3, 13),
    }
    check_streamfunction(phi)

    # phi_epsilon = epsilon^(-1/2) phi_0(x/epsilon);
    # u_epsilon = epsilon^(-1/2) u_0(x/epsilon);
    # eta_epsilon = epsilon^(-5/2) eta_0(X/epsilon).
    energy_exponent = 2 * F(-1, 2) + 3
    enstrophy_exponent = 2 * (F(-1, 2) - 1) + 3
    eta_l2_exponent = 2 * F(-5, 2) + 5
    eta_lorentz_51_exponent = F(-5, 2) + F(5, 5)

    assert energy_exponent == 2
    assert enstrophy_exponent == 0
    assert eta_l2_exponent == 0
    assert eta_lorentz_51_exponent == F(-3, 2)

    print("PASS: exact divergence-free streamfunction construction")
    print("PASS: exact omega_theta/r = -Delta_5(phi) identity")
    print("PASS: kinetic energy scales as epsilon^2")
    print("PASS: enstrophy and lifted eta L2 stay scale-invariant")
    print("PASS: lifted eta L^(5,1) scales as epsilon^(-3/2)")


if __name__ == "__main__":
    main()
