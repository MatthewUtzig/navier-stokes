#!/usr/bin/env python3
"""Exact-rational audit of the first subleading DSS pressure resonance.

No third-party packages are required. All polynomial and radial-rational
operations use fractions.Fraction.
"""
from collections import defaultdict
from fractions import Fraction as Q


def clean_poly(p):
    return {k: v for k, v in p.items() if v}


def padd(a, b):
    out = defaultdict(Q)
    out.update(a)
    for key, value in b.items():
        out[key] += value
    return clean_poly(out)


def pscale(a, c):
    c = Q(c)
    return clean_poly({key: c * value for key, value in a.items()})


def pmul(a, b):
    out = defaultdict(Q)
    for ea, va in a.items():
        for eb, vb in b.items():
            out[tuple(ea[i] + eb[i] for i in range(3))] += va * vb
    return clean_poly(out)


def pdiff(a, axis):
    out = {}
    for exponent, value in a.items():
        if exponent[axis]:
            e = list(exponent)
            factor = e[axis]
            e[axis] -= 1
            out[tuple(e)] = value * factor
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


# A radial-rational term (a,b,c,m) denotes x^a y^b z^c / r^m.
def clean_rat(a):
    return {k: v for k, v in a.items() if v}


def radd(a, b):
    out = defaultdict(Q)
    out.update(a)
    for key, value in b.items():
        out[key] += value
    return clean_rat(out)


def rscale(a, c):
    c = Q(c)
    return clean_rat({key: c * value for key, value in a.items()})


def rmul(a, b):
    out = defaultdict(Q)
    for ea, va in a.items():
        for eb, vb in b.items():
            out[tuple(ea[i] + eb[i] for i in range(3)) + (ea[3] + eb[3],)] += va * vb
    return clean_rat(out)


def rdiff(a, axis):
    out = defaultdict(Q)
    for key, value in a.items():
        e = list(key[:3])
        m = key[3]
        if e[axis]:
            ee = e.copy()
            factor = ee[axis]
            ee[axis] -= 1
            out[tuple(ee) + (m,)] += value * factor
        if m:
            ee = e.copy()
            ee[axis] += 1
            out[tuple(ee) + (m + 2,)] -= value * m
    return clean_rat(out)


def normalize_radial(a):
    """Write a homogeneous rational expression as P(x)/r^M."""
    if not a:
        return 0, {}
    M = max(key[3] for key in a)
    poly = {}
    for key, value in a.items():
        exponent, m = key[:3], key[3]
        radial_power = M - m
        assert radial_power >= 0 and radial_power % 2 == 0
        term = pmul({exponent: value}, ppow(R2, radial_power // 2))
        poly = padd(poly, term)
    return M, poly


def divergence(v):
    return radd(radd(rdiff(v[0], 0), rdiff(v[1], 1)), rdiff(v[2], 2))


def double_divergence_cross(a, b):
    out = {}
    for i in range(3):
        for j in range(3):
            fij = radd(rmul(a[i], b[j]), rmul(b[i], a[j]))
            out = radd(out, rdiff(rdiff(fij, j), i))
    return out


def main():
    # W0 = grad(x*y/r^2) x e3, homogeneous degree -1.
    f = {(1, 1, 0, 2): Q(1)}
    grad_f = [rdiff(f, i) for i in range(3)]
    W0 = [grad_f[1], rscale(grad_f[0], -1), {}]

    # W1 = grad(x/r^3) x e2, homogeneous degree -3.
    g = {(1, 0, 0, 3): Q(1)}
    grad_g = [rdiff(g, i) for i in range(3)]
    W1 = [grad_g[2], {}, rscale(grad_g[0], -1)]

    assert divergence(W0) == {}
    assert divergence(W1) == {}

    source = double_divergence_cross(W0, W1)
    denominator_power, source_numerator = normalize_radial(source)
    assert denominator_power == 11
    assert all(sum(e) == 5 for e in source_numerator)

    expected_numerator = {
        (2, 2, 1): Q(126),
        (2, 0, 3): Q(-6),
        (0, 4, 1): Q(18),
        (0, 2, 3): Q(12),
        (0, 0, 5): Q(-6),
    }
    assert source_numerator == expected_numerator

    # Factor source = 6*r^(-11)*Q5, then decompose
    # Q5 = H5 + r^2*H3 + r^4*H1 into harmonic homogeneous polynomials.
    q5 = pscale(source_numerator, Q(1, 6))
    h1 = pscale(plap(plap(q5)), Q(1, 280))
    h3 = pscale(padd(plap(q5), pscale(pmul(R2, h1), -28)), Q(1, 18))
    h5 = padd(
        padd(q5, pscale(pmul(R2, h3), -1)),
        pscale(pmul(ppow(R2, 2), h1), -1),
    )

    assert plap(h1) == {}
    assert plap(h3) == {}
    assert plap(h5) == {}
    assert padd(padd(h5, pmul(R2, h3)), pmul(ppow(R2, 2), h1)) == q5
    assert h3 == {
        (2, 0, 1): Q(6, 5),
        (0, 2, 1): Q(21, 5),
        (0, 0, 3): Q(-9, 5),
    }

    # At k=1, l=3 is resonant:
    # (2+6k+4k^2)-l(l+1) = 12-12 = 0.
    k, ell = 1, 3
    resonance_eigenvalue = 2 + 6 * k + 4 * k * k - ell * (ell + 1)
    assert resonance_eigenvalue == 0

    # The resonant source is 6*H3. Since L_1(eta*H3) = -7*H3,
    # the pressure needs +(6/7)*eta*H3 in this example.
    secular_pressure_coefficient = Q(6, 7)
    assert -7 * secular_pressure_coefficient == -6

    print("PASS: exact-rational divergence-free cross-pressure calculation")
    print("source = 6*r^(-11)*Q5")
    print("H3 = (3/5)*z*(2*x^2+7*y^2-3*z^2)")
    print("resonant_degree=3")
    print("resonant_source_coefficient=6")
    print("required_secular_pressure_coefficient=6/7")
    print("Scope: algebraic homogeneous example only; not a Navier-Stokes profile or blow-up proof.")


if __name__ == "__main__":
    main()
