#!/usr/bin/env python3
"""Exact polynomial checks for DSS radial operators and coefficient scaling."""
from fractions import Fraction as Q


def clean(p):
    return {n: c for n, c in p.items() if c}


def add(a, b):
    out = dict(a)
    for n, c in b.items():
        out[n] = out.get(n, Q(0)) + c
    return clean(out)


def scale(a, c):
    c = Q(c)
    return clean({n: c * v for n, v in a.items()})


def deriv(a):
    return clean({n - 1: Q(n) * c for n, c in a.items() if n})


def second(a):
    return deriv(deriv(a))


def op_product(a, b, f):
    """Apply (D+a)(D+b) to a polynomial f(eta)."""
    return add(add(second(f), scale(deriv(f), a + b)), scale(f, a * b))


def drift_action(k, f):
    """Apply d_s + 1/2(r d_r + 1) to r^(-1-2k) f(log r-s/2)."""
    alpha = -1 - 2 * k
    return add(
        scale(deriv(f), Q(-1, 2)),
        scale(add(scale(f, alpha), add(deriv(f), f)), Q(1, 2)),
    )


def velocity_laplacian(k, ell, f):
    return add(
        op_product(-1 - 2 * k, -2 * k, f),
        scale(f, -ell * (ell + 1)),
    )


def pressure_laplacian(k, ell, g):
    return add(
        op_product(-2 - 2 * k, -1 - 2 * k, g),
        scale(g, -ell * (ell + 1)),
    )


def main():
    samples = [
        {0: Q(1)},
        {1: Q(1)},
        {0: Q(2, 3), 1: Q(-5, 7), 2: Q(3, 11)},
        {0: Q(-1, 5), 1: Q(2, 7), 2: Q(-3, 13), 4: Q(5, 17)},
    ]

    for k in range(17):
        ell = 2 * k + 1
        for f in samples:
            assert drift_action(k, f) == scale(f, -k)

            assert pressure_laplacian(k, ell, {0: Q(1)}) == {}
            assert pressure_laplacian(k, ell, {1: Q(1)}) == {0: Q(-(4 * k + 3))}

            expanded = add(
                add(second(f), scale(deriv(f), -(3 + 4 * k))),
                scale(f, 2 + 6 * k + 4 * k * k - ell * (ell + 1)),
            )
            assert pressure_laplacian(k, ell, f) == expanded

            alpha = -1 - 2 * k
            expanded_velocity = add(
                add(second(f), scale(deriv(f), 2 * alpha + 1)),
                scale(f, alpha * (alpha + 1) - ell * (ell + 1)),
            )
            assert velocity_laplacian(k, ell, f) == expanded_velocity

        for a in range(k + 1):
            b = k - a
            assert (-1 - 2 * a) + (-1 - 2 * b) - 1 == -3 - 2 * k

    print("PASS: DSS drift, velocity Laplacian, pressure Laplacian, and resonance")
    print("Exact rational polynomial checks: k=0..16")
    print("At ell=2k+1: L_k(1)=0 and L_k(eta)=-(4k+3).")


if __name__ == "__main__":
    main()
