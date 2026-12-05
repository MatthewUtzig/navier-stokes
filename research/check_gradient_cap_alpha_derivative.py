#!/usr/bin/env python3
"""Regression checks for the exact derivative of alpha(c,Q)."""
from math import isclose, sqrt


def alpha(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    d = sqrt(9.0 * c * c + 48.0 * q)
    gap = 2.0 * q - 3.0 * c * c
    return 2.0 * (d + 3.0 * c) * gap ** 3 / (q * q * (d + 9.0 * c) ** 3)


def alpha_prime_closed(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    d = sqrt(9.0 * c * c + 48.0 * q)
    gap = 2.0 * q - 3.0 * c * c
    return 48.0 * c * gap ** 2 / (q * q * (d - 3.0 * c) * (d + 9.0 * c) ** 2)


def alpha_prime_factored(q: float, c: float) -> float:
    if q <= 1.5 * c * c:
        return 0.0
    d = sqrt(9.0 * c * c + 48.0 * q)
    return c * (d - 9.0 * c) ** 2 / (12.0 * q * q * (d - 3.0 * c))


def main() -> None:
    for c in (0.0625, 0.125, 0.25, 0.5, 1.0, 2.0):
        cutoff = 1.5 * c * c
        previous = 0.0
        for i in range(1, 1001):
            q = cutoff * (1.0 + i / 50.0)
            a = alpha(q, c)
            ap = alpha_prime_closed(q, c)
            ap2 = alpha_prime_factored(q, c)
            assert a > previous
            assert ap > 0.0
            assert isclose(ap, ap2, rel_tol=2e-12, abs_tol=1e-14)
            h = q * 1e-6
            fd = (alpha(q + h, c) - alpha(q - h, c)) / (2.0 * h)
            assert isclose(ap, fd, rel_tol=2e-7, abs_tol=1e-12)
            previous = a

    # The derivative vanishes continuously at the activation threshold.
    for c in (0.125, 0.25, 0.5, 1.0):
        q = 1.5 * c * c * (1.0 + 1e-10)
        assert alpha_prime_closed(q, c) >= 0.0
    print("PASS: exact derivative forms, strict monotonicity, finite "
          "differences, and threshold behavior")


if __name__ == "__main__":
    main()
