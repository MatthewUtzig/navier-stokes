#!/usr/bin/env python3
"""Exact exponent checks for the all-finite-p divergence-free pulse construction."""
from fractions import Fraction

# r_n = 2^-n and |I_n| = c 2^-n^2.
# Gradient-energy summand is 2^(-n^2 + 2n).
# L^p spacetime summand is 2^(-n^2 + n(3p/2 - 3)).

def exponent(n: int, p: Fraction) -> Fraction:
    return -n*n + n*(Fraction(3, 2)*p - 3)


def first_decreasing_tail_index(p: Fraction) -> int:
    # For n >= N, exponent(n+1)-exponent(n) < 0.
    # Difference = -2n-1 + 3p/2 - 3.
    n = 1
    while exponent(n, p) >= 0 or -2*n - 1 + Fraction(3, 2)*p - 3 >= 0:
        n += 1
    return n


def main() -> None:
    samples = [Fraction(2), Fraction(3), Fraction(4), Fraction(10), Fraction(100), Fraction(1000)]
    for p in samples:
        N = first_decreasing_tail_index(p)
        assert exponent(N, p) < 0
        assert exponent(N+1, p) < exponent(N, p)
        print(f"p={p}: exponent(N={N})={exponent(N,p)}; ratio thereafter decays geometrically or faster")
    # Gradient series exponent is -n^2+2n; its ratio is 2^(-2n+1), <1 for n>=1.
    for n in range(2, 20):
        assert (- (n+1)**2 + 2*(n+1)) < (-n*n + 2*n)
    # Peak tail Lp power tends to +infinity iff p>2.
    for p in [Fraction(3), Fraction(4), Fraction(10)]:
        assert Fraction(3) - Fraction(3, 2)*p < 0
    assert Fraction(3) - Fraction(3, 2)*Fraction(2) == 0
    print("PASS: exact rational exponent checks; this verifies scaling algebra, not a PDE solution.")

if __name__ == "__main__":
    main()
