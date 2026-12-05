#!/usr/bin/env python3
"""Exact rational verification of the differentiated Riesz-kernel moment."""
from fractions import Fraction
from itertools import product


def delta(a: int, b: int) -> Fraction:
    return Fraction(int(a == b), 1)


def sphere_second(a: int, b: int) -> Fraction:
    return delta(a, b) / 3


def sphere_fourth(i: int, j: int, k: int, ell: int) -> Fraction:
    return (
        delta(i, j) * delta(k, ell)
        + delta(i, k) * delta(j, ell)
        + delta(i, ell) * delta(j, k)
    ) / 15


def differentiated_kernel_first_moment(
    i: int, j: int, k: int, ell: int
) -> Fraction:
    """Average of (d_k K_ij)(n) n_ell, omitting the common scalar."""
    return (
        -3 * delta(i, j) * sphere_second(k, ell)
        - 3 * delta(i, k) * sphere_second(j, ell)
        - 3 * delta(j, k) * sphere_second(i, ell)
        + 15 * sphere_fourth(i, j, k, ell)
    )


def verify_all() -> int:
    checked = 0
    for indices in product(range(3), repeat=4):
        value = differentiated_kernel_first_moment(*indices)
        if value != 0:
            raise AssertionError(f"nonzero moment at {indices}: {value}")
        checked += 1
    return checked


if __name__ == "__main__":
    count = verify_all()
    print(f"PASS: {count}/81 exact rational tensor components vanish")
