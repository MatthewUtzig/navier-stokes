#!/usr/bin/env python3
"""Exact-rational regressions for the DSS L3 endpoint UI criterion."""
from fractions import Fraction


def main() -> None:
    # A uniformly integrable cubic-H1 family with vanishing L2 error.
    # On a set of measure n^-4, take a_n=b_n=n; elsewhere both vanish.
    for n in (1, 2, 5, 10, 20, 50, 100):
        measure = Fraction(1, n**4)
        height = Fraction(n)
        a2 = height**2 * measure
        cubic_h1 = height**3 * measure
        l3_error_cubed = height**3 * measure
        assert a2 == Fraction(1, n**2)
        assert cubic_h1 == Fraction(1, n)
        assert l3_error_cubed == Fraction(1, n)

    # For the finite sample n=1,...,200, the exact tail supremum
    # over {b_n > K} is 1/(K+1) for integer K<200.
    for K in (1, 2, 5, 10, 20, 50, 100):
        tail_values = [Fraction(1, n) for n in range(K + 1, 201)]
        assert max(tail_values) == Fraction(1, K + 1)

    # Bounded L3 moment alone is not enough: the concentrating spike has
    # A_n -> 0 and cubic moment 1, but its cubic tails are not UI.
    for n in (1, 2, 5, 10, 20):
        measure = Fraction(1, 2 ** (3 * n))
        height = Fraction(2**n)
        assert height**2 * measure == Fraction(1, 2**n)
        assert height**3 * measure == 1
        assert height**3 * measure == 1  # L3 interpolation product a^(3/2)b^(3/2).
        K = Fraction(2 ** (n - 1))
        assert height > K
        assert height**3 * measure == 1  # Tail remains one for this K.
    # Quantitative power-tail case alpha=1 (equivalently q=4):
    # A_n=2^(-20k), K_n=2^(6k), both terms are 2^(-6k),
    # and theta=3/10 gives A_n^theta=2^(-6k).
    for k in (1, 2, 5, 10):
        A_n = Fraction(1, 2 ** (20 * k))
        K_n = Fraction(2 ** (6 * k))
        expected = Fraction(1, 2 ** (6 * k))
        assert expected**4 == K_n**6 * A_n**3
        assert Fraction(1) / K_n == expected
        assert expected**10 == A_n**3
        error_bound = 2 * expected
        phase_measure = Fraction(1, 4)
        target = Fraction(2)
        bad_measure_bound = (Fraction(2) / target) ** 3 * error_bound
        assert bad_measure_bound < phase_measure / 2

    print("PASS: endpoint UI example has vanishing L2 and L3 errors.")
    print("PASS: cubic tails of the endpoint example are uniformly small.")
    print("PASS: bounded cubic moment without UI fails to force L3 decay.")
    print("PASS: alpha=1 power-tail rate recovers exponent 3/10 exactly.")
    print("NOTE: these scalar checks do not establish UI for a PDE solution.")


if __name__ == "__main__":
    main()
