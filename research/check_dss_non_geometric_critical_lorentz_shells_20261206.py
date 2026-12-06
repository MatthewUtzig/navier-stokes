#!/usr/bin/env python3
"""Exact-rational regression for non-geometric critical Lorentz shell tails."""
from fractions import Fraction


def shell_lower_bound_cubed(c: Fraction, q: int, Q: Fraction) -> Fraction:
    """Cube of J >= (3/q)c^(q/3)(1-Q^(-q/3))."""
    if not isinstance(c, Fraction) or not isinstance(Q, Fraction):
        raise TypeError("c and Q must be Fractions")
    if c <= 0 or not isinstance(q, int) or isinstance(q, bool) or q < 1 or Q <= 1:
        raise ValueError("require c>0, integer q>=1, Q>1")
    if q % 3 != 0:
        raise ValueError("exact-rational checker requires q divisible by three")
    return Fraction(27, q**3) * c**q * (1 - Q**(-(q // 3)))**3


def verify_actual_shell(A: Fraction, Vprev: Fraction, V: Fraction,
                        q: int, Q: Fraction) -> None:
    assert A > 0 and V > Vprev > 0 and V / Vprev >= Q > 1
    assert q >= 1 and q % 3 == 0  # exact rational exponent q/3
    c = A**3 * V
    actual_cubed = Fraction(27, q**3) * c**q * (1 - (Vprev / V)**(q // 3))**3
    lower_cubed = shell_lower_bound_cubed(c, q, Q)
    assert actual_cubed >= lower_cubed > 0


def main() -> None:
    cases = [
        (Fraction(2, 3), Fraction(7, 5), Fraction(3, 2)),
        (Fraction(5, 4), Fraction(11, 3), Fraction(2)),
        (Fraction(7, 9), Fraction(13, 4), Fraction(7, 3)),
        (Fraction(3, 2), Fraction(5, 7), Fraction(8)),
    ]
    count = 0
    for A, Vprev, Q in cases:
        for ratio in (Q, Q + 1, 2 * Q + 1):
            V = Vprev * ratio
            for q in (3, 6, 9, 12):
                verify_actual_shell(A, Vprev, V, q, Q)
                count += 1
    print(f"PASS: {count} exact-rational actual-shell lower-bound comparisons")


if __name__ == "__main__":
    main()
