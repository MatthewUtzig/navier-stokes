#!/usr/bin/env python3
"""Exact-rational rate checks for the physical-to-similarity H1 bridge."""
from fractions import Fraction


def main() -> None:
    # Choose P=2 log(2) and n=4m, so exp((n+1)P/2)=2^(4m+1).
    slow_products = []
    critical_products = []
    fast_products = []

    for m in (1, 2, 3, 4, 5, 8, 10):
        weight = Fraction(2 ** (4 * m + 1))

        # Slower-than-critical tracking: A_n and D_n both tend to zero
        # and D_n is summable, but the weighted product stays equal to 2.
        A_slow = Fraction(1, 2 ** (2 * m))
        D_slow = Fraction(1, 2 ** (2 * m))
        slow_products.append(weight * A_slow * D_slow)
        assert slow_products[-1] == 2

        # Critical tracking A_n=exp(-nP/2)=2^(-4m), with summable
        # physical dissipation D_n=(m+1)^(-2): weighted product -> 0.
        A_critical = Fraction(1, 2 ** (4 * m))
        D_critical = Fraction(1, (m + 1) ** 2)
        critical_products.append(weight * A_critical * D_critical)
        assert critical_products[-1] == Fraction(2, (m + 1) ** 2)

        # Faster tracking works even with merely bounded D_n.
        A_fast = Fraction(1, 2 ** (6 * m))
        D_bounded = Fraction(1)
        fast_products.append(weight * A_fast * D_bounded)
        assert fast_products[-1] == Fraction(2, 2 ** (2 * m))

    assert all(value == 2 for value in slow_products)
    assert all(left > right for left, right in zip(critical_products, critical_products[1:]))
    assert all(left > right for left, right in zip(fast_products, fast_products[1:]))

    # Check the perturbation bound B_n <= A_n + 2 G_R + 2 weight D_n
    # and its product with A_n for a critical-rate sequence.
    G_R = Fraction(1)
    product_uppers = []
    for m in (1, 2, 3, 4, 5, 8, 10):
        weight = Fraction(2 ** (4 * m + 1))
        A_n = Fraction(1, 2 ** (4 * m))
        D_n = Fraction(1, (m + 1) ** 2)
        B_n_upper = A_n + 2 * G_R + 2 * weight * D_n
        product_upper = A_n * B_n_upper
        assert product_upper > 0
        product_uppers.append(product_upper)
    assert all(left > right for left, right in zip(product_uppers, product_uppers[1:]))

    print("PASS: similarity-gradient scaling contributes exp((n+1)P/2).")
    print("PASS: finite dissipation plus subcritical tracking rate is insufficient.")
    print("PASS: critical exp(-nP/2) tracking plus D_n->0 closes the product.")
    print("PASS: faster tracking closes the product with bounded D_n.")
    print("NOTE: exact-rational rate checks do not establish the candidate tracking rate.")


if __name__ == "__main__":
    main()
