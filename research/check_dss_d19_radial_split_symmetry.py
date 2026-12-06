#!/usr/bin/env python3
"""Exact Gaussian-rational checks for D19 radial-pair symmetry reduction."""
from fractions import Fraction as Q
from itertools import product


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def gscale(a, scalar):
    return (a[0] * scalar, a[1] * scalar)


def value(seed):
    return (Q((seed * 7) % 13 - 6, 5),
            Q((seed * 11) % 17 - 8, 7))


def build_fields(k, band):
    return {
        (a, n, j): value(1 + a * 101 + (n + band) * 17 + j * 3 + k * 211)
        for a in range(k + 1)
        for n in range(-band, band + 1)
        for j in range(3)
    }


def build_symmetric_kernel():
    kernel = [[value(31 + i * 3 + j) for j in range(3)]
              for i in range(3)]
    for i in range(3):
        for j in range(i):
            kernel[i][j] = kernel[j][i]
    return kernel


def bilinear(fields, kernel, a, b, n):
    total = (Q(0), Q(0))
    for i, j in product(range(3), repeat=2):
        term = gmul(gmul(fields[a, n, j], fields[b, -n, i]),
                    kernel[i][j])
        total = gadd(total, term)
    return total


def full_coefficient(k, band, fields, kernel):
    total = (Q(0), Q(0))
    for a in range(k + 1):
        for n in range(-band, band + 1):
            total = gadd(total, bilinear(fields, kernel, a, k - a, n))
    return total


def reduced_coefficient(k, band, fields, kernel):
    total = (Q(0), Q(0))
    for a in range((k + 1) // 2):
        for n in range(-band, band + 1):
            pair = bilinear(fields, kernel, a, k - a, n)
            total = gadd(total, gscale(pair, Q(2)))
    if k % 2 == 0:
        a = k // 2
        for n in range(-band, band + 1):
            total = gadd(total, bilinear(fields, kernel, a, a, n))
    return total


def check_odd_and_even_orders():
    kernel = build_symmetric_kernel()
    cases = 0
    for k in range(1, 20):
        for band in (0, 1, 3):
            fields = build_fields(k, band)
            full = full_coefficient(k, band, fields, kernel)
            reduced = reduced_coefficient(k, band, fields, kernel)
            assert full == reduced, (k, band, full, reduced)
            cases += 1
    return cases


def check_nonsymmetric_kernel_is_rejected():
    zero = (Q(0), Q(0))
    one = (Q(1), Q(0))
    fields = {(a, 0, j): zero for a in range(2) for j in range(3)}
    fields[0, 0, 0] = one
    fields[1, 0, 1] = one
    kernel = [[zero for _ in range(3)] for _ in range(3)]
    kernel[0][1] = one
    full = full_coefficient(1, 0, fields, kernel)
    reduced = reduced_coefficient(1, 0, fields, kernel)
    assert full != reduced
    return 1


def main():
    count = check_odd_and_even_orders()
    negative = check_nonsymmetric_kernel_is_rejected()
    print(f"PASS: exact Gaussian-rational pairing identity ({count} cases)")
    print(f"PASS: nonsymmetric-kernel counterexample ({negative} case)")


if __name__ == "__main__":
    main()
