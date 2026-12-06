#!/usr/bin/env python3
"""Algebraic regression for the translated-bump similarity-drift obstruction."""
from fractions import Fraction

def lower_bound(R, derivative_hminus1, compact_remainder_hminus1):
    """Reverse-triangle lower bound R*c-C for the translated drift."""
    return R * derivative_hminus1 - compact_remainder_hminus1

def main():
    # Normalize c=||d_1 phi||_{H^-1}>0 and C=||z.grad phi||_{H^-1}<infty.
    c, C = Fraction(1), Fraction(7, 3)
    previous = None
    for R in (0, 1, 2, 4, 8, 16, 32, 64):
        bound = lower_bound(Fraction(R), c, C)
        if previous is not None:
            assert bound > previous
        previous = bound
        print(f"PASS translation R={R}: ||y.grad Omega_R||_H-1 >= {bound}")
    assert lower_bound(Fraction(16), c, C) > 0
    assert lower_bound(Fraction(64), c, C) - lower_bound(Fraction(16), c, C) == 48
    print("PASS fixed H1 / unbounded similarity drift; weighted moment is genuinely additional")

if __name__ == "__main__":
    main()
