#!/usr/bin/env python3
"""Exact scaling/algebra checks for compact axisymmetric data with nonzero swirl."""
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


def check_meridional(phi):
    phir, phiz = dr(phi), dz(phi)
    ur = scale(F(-1), rshift(phiz))
    uz = add(scale(F(2), phi), rshift(phir))
    div_r = add(dr(rshift(ur)), rshift(dz(uz)))
    assert not div_r, div_r
    omega = add(dz(ur), scale(F(-1), dr(uz)))
    r_delta5 = add(rshift(add(dr(phir), dz(phiz))), scale(F(3), phir))
    assert add(omega, r_delta5) == {}, (omega, r_delta5)


def check_swirl(xi):
    utheta = rshift(xi)
    omega_r = scale(F(-1), dz(utheta))
    expected_omega_r = scale(F(-1), rshift(dz(xi)))
    assert omega_r == expected_omega_r

    # r * omega_z = d_r(r u_theta) = r * (2 xi + r xi_r).
    lhs = dr(rshift(utheta))
    rhs = rshift(add(scale(F(2), xi), rshift(dr(xi))))
    assert lhs == rhs, (lhs, rhs)


def main():
    phi = {
        (0, 0): F(1, 3), (2, 0): F(-2, 5), (0, 1): F(3, 7),
        (0, 2): F(-1, 4), (2, 1): F(5, 9), (4, 0): F(2, 11),
    }
    xi = {
        (0, 0): F(1, 2), (2, 0): F(-3, 5), (0, 1): F(4, 7),
        (2, 1): F(2, 9), (0, 2): F(-1, 3),
    }
    check_meridional(phi)
    check_swirl(xi)

    # phi_e = e^(-1/2) phi_0(x/e), xi_e = e^(-3/2) xi_0(X/e).
    exponents = {
        "meridional_and_swirl_kinetic_energy": 2 * F(-1, 2) + 3,
        "meridional_enstrophy": 2 * (F(-1, 2) - 1) + 3,
        "swirl_energy": 2 * F(-3, 2) + 5,
        "swirl_enstrophy": 2 * (F(-3, 2) - 1) + 5,
        "eta_l2_squared": 2 * F(-5, 2) + 5,
        "eta_lorentz_l51": F(-5, 2) + F(5, 5),
    }
    assert exponents["meridional_and_swirl_kinetic_energy"] == 2
    assert exponents["meridional_enstrophy"] == 0
    assert exponents["swirl_energy"] == 2
    assert exponents["swirl_enstrophy"] == 0
    assert exponents["eta_l2_squared"] == 0
    assert exponents["eta_lorentz_l51"] == F(-3, 2)

    print("PASS: smooth axisymmetric divergence-free meridional field")
    print("PASS: nonzero swirl velocity and vorticity formulas")
    print("PASS: total kinetic energy scales as epsilon^2")
    print("PASS: meridional and swirl enstrophy remain bounded")
    print("PASS: eta L2 remains fixed while eta L^(5,1) grows as epsilon^(-3/2)")


if __name__ == "__main__":
    main()
