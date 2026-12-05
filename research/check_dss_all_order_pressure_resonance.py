#!/usr/bin/env python3
"""Exact-rational checks for the all-order DSS pressure-resonance family.

Only the Python standard library is used.
"""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb


def clean_poly(p):
    return {e: c for e, c in p.items() if c}


def padd(a, b):
    out = defaultdict(Q)
    out.update(a)
    for e, c in b.items():
        out[e] += c
    return clean_poly(out)


def pscale(a, c):
    c = Q(c)
    return clean_poly({e: c * v for e, v in a.items()})


def pmul(a, b):
    out = defaultdict(Q)
    for ea, ca in a.items():
        for eb, cb in b.items():
            out[tuple(ea[i] + eb[i] for i in range(3))] += ca * cb
    return clean_poly(out)


def pdiff(a, axis):
    out = {}
    for e, c in a.items():
        if e[axis]:
            ee = list(e)
            factor = ee[axis]
            ee[axis] -= 1
            out[tuple(ee)] = c * factor
    return clean_poly(out)


def plap(a):
    return padd(
        padd(pdiff(pdiff(a, 0), 0), pdiff(pdiff(a, 1), 1)),
        pdiff(pdiff(a, 2), 2),
    )


R2 = {(2, 0, 0): Q(1), (0, 2, 0): Q(1), (0, 0, 2): Q(1)}


def ppow(a, n):
    out = {(0, 0, 0): Q(1)}
    for _ in range(n):
        out = pmul(out, a)
    return out


def real_zeta_power(n):
    """Re((x+i*y)^n), as an exact homogeneous polynomial."""
    return {
        (n - 2 * j, 2 * j, 0): Q((-1) ** j * comb(n, 2 * j))
        for j in range(n // 2 + 1)
    }


# A radial-rational term (a,b,c,m) denotes x^a*y^b*z^c/r^m.
def clean_rat(a):
    return {e: c for e, c in a.items() if c}


def radd(a, b):
    out = defaultdict(Q)
    out.update(a)
    for e, c in b.items():
        out[e] += c
    return clean_rat(out)


def rscale(a, c):
    c = Q(c)
    return clean_rat({e: c * v for e, v in a.items()})


def rmul(a, b):
    out = defaultdict(Q)
    for ea, ca in a.items():
        for eb, cb in b.items():
            out[tuple(ea[i] + eb[i] for i in range(3)) + (ea[3] + eb[3],)] += ca * cb
    return clean_rat(out)


def rdiff(a, axis):
    out = defaultdict(Q)
    for e, c in a.items():
        xyz = list(e[:3])
        m = e[3]
        if xyz[axis]:
            ee = xyz.copy()
            factor = ee[axis]
            ee[axis] -= 1
            out[tuple(ee) + (m,)] += c * factor
        if m:
            ee = xyz.copy()
            ee[axis] += 1
            out[tuple(ee) + (m + 2,)] -= c * m
    return clean_rat(out)


def rat_from_poly(poly, radial_power, extra=(0, 0, 0), scale=1):
    out = {}
    for e, c in poly.items():
        ee = tuple(e[i] + extra[i] for i in range(3))
        out[ee + (radial_power,)] = c * Q(scale)
    return clean_rat(out)


def normalize_to_M(a, M):
    """Express a homogeneous rational function with denominator r^M."""
    out = {}
    for e, c in a.items():
        xyz, m = e[:3], e[3]
        d = M - m
        assert d >= 0 and d % 2 == 0, (e, M)
        out = padd(out, pmul({xyz: c}, ppow(R2, d // 2)))
    return out


def divergence(v):
    return radd(radd(rdiff(v[0], 0), rdiff(v[1], 1)), rdiff(v[2], 2))


def double_divergence_cross(a, b):
    out = {}
    for i in range(3):
        for j in range(3):
            fij = radd(rmul(a[i], b[j]), rmul(b[i], a[j]))
            out = radd(out, rdiff(rdiff(fij, j), i))
    return out


def highest_mode_coefficients(poly, ell):
    """Return t^2 and (1-t^2) coefficients of the cos(ell*phi) mode."""
    A = Q(0)
    B = Q(0)
    for (a, b, c), coefficient in poly.items():
        assert b % 2 == 0
        if c == 2 and a + b == ell:
            A += coefficient * Q(2 ** (1 - ell)) * ((-1) ** (b // 2))
        elif c == 0 and a + b == ell + 2:
            B += coefficient * Q(1, 2 ** (ell + 1)) * ((-1) ** (b // 2)) * (a - b)
    return A, B


def homogeneous_degrees(v):
    return {sum(e[:3]) - e[3] for component in v for e in component}


def main():
    # U = e3/r + z*(x,y,z)/r^3.
    U = [
        {(1, 0, 1, 3): Q(1)},
        {(0, 1, 1, 3): Q(1)},
        {(0, 0, 0, 1): Q(1), (0, 0, 2, 3): Q(1)},
    ]
    assert homogeneous_degrees(U) == {-1}
    assert normalize_to_M(divergence(U), 5) == {}

    for k in range(1, 9):
        ell = 2 * k + 1
        H = real_zeta_power(2 * k)
        Hx = pdiff(H, 0)
        g = {e + (4 * k,): c for e, c in H.items()}

        # V_k = grad(g_k) x e2 = (g_z, 0, -g_x).
        grad_g = [rdiff(g, axis) for axis in range(3)]
        Vk = [grad_g[2], {}, rscale(grad_g[0], -1)]
        assert homogeneous_degrees(Vk) == {-1 - 2 * k}
        assert normalize_to_M(divergence(Vk), 4 * k + 4) == {}

        direct = double_divergence_cross(U, Vk)
        assert homogeneous_degrees([direct]) == {-4 - 2 * k}

        # Closed form obtained by differentiating U and using Euler's identity.
        formula = radd(
            radd(
                rat_from_poly(Hx, 4 * k + 3, scale=2 * (2 * k + 1)),
                rat_from_poly(Hx, 4 * k + 5, extra=(0, 0, 2), scale=-(20 * k + 6)),
            ),
            rat_from_poly(pmul({(1, 0, 0): Q(1)}, H), 4 * k + 5, scale=-16 * k * k),
        )

        common_denominator = 4 * k + 7
        direct_poly = normalize_to_M(direct, common_denominator)
        formula_poly = normalize_to_M(formula, common_denominator)
        assert direct_poly == formula_poly, f"closed form mismatch at k={k}"

        assert all(sum(e) == ell + 2 for e in direct_poly)
        assert all(e[2] % 2 == 0 for e in direct_poly)
        A, B = highest_mode_coefficients(direct_poly, ell)
        assert A == B == Q(-8 * k * k), (k, A, B)

        H_ell = real_zeta_power(ell)
        assert plap(H_ell) == {}
        resonance_eigenvalue = 2 + 6 * k + 4 * k * k - ell * (ell + 1)
        assert resonance_eigenvalue == 0

        # L_k(eta*H_ell)=-(4k+3)H_ell; L_k P_k=-S_k.
        secular = Q(-8 * k * k, 4 * k + 3)
        assert -(4 * k + 3) * secular == 8 * k * k

        print(
            f"k={k:2d} ell={ell:2d} "
            f"resonant_source={-8*k*k:5d} "
            f"secular_pressure={secular}"
        )

    print("PASS: exact-rational all-order resonance checks for k=1..8")
    print("Scope: homogeneous divergence-free coefficient pairs only; not an NS profile or blow-up proof.")


if __name__ == "__main__":
    main()
